# None-Guard Cookbook

Every variation of the "LLM returned a None where a string was expected" bug, with the fix.

## Background

Python's `csv.DictReader` doesn't strictly guarantee `""` for empty cells in all configurations. With ragged rows, columns past the last comma may come back as `None`. When the LLM occasionally returns a row with `keep,,,...` (omitting confidence/rationale), the downstream code crashes if those fields are dereferenced as strings.

The general principle: **`dict.get(key, default)` only returns the default if the KEY is missing. If the key is present but the VALUE is None, `.get()` returns None.**

## Variant 1 — `.lower()` on get

```python
# WRONG
row.get("decision", "").lower()

# RIGHT
(row.get("decision") or "").lower()
```

## Variant 2 — `.strip()` on get

```python
# WRONG
row.get("rationale", "").strip()

# RIGHT
(row.get("rationale") or "").strip()
```

## Variant 3 — comparison with strip

```python
# WRONG
if row.get("decision", "").strip() == "keep":

# RIGHT
if (row.get("decision") or "").strip().lower() == "keep":
```

## Variant 4 — `Counter` over generator

```python
# WRONG — crashes if any value is None
Counter(r.get("decision", "").lower() for r in rows)

# RIGHT
Counter((r.get("decision") or "").lower() for r in rows)
```

## Variant 5 — chained access through a nested dict

```python
# WRONG — outer .get can return None if key missing AND parent default is None-able
data.get("decisions", {}).get("primary", "").lower()
# This is actually safe IF "decisions" being missing returns {} — but if "decisions"
# is present and equals None (not missing!), it crashes on .get of None.

# RIGHT
(data.get("decisions") or {}).get("primary", "").lower()
# And if "primary" can also be None:
((data.get("decisions") or {}).get("primary") or "").lower()
```

## Variant 6 — list comprehension filter

```python
# WRONG
keep_keys = [r["item_key"] for r in rows if r["decision"].lower() == "keep"]

# RIGHT
keep_keys = [r["item_key"] for r in rows
             if (r.get("decision") or "").lower() == "keep"]
```

## Variant 7 — JSON parse paths

```python
# WRONG — if the LLM omits a field, `data["confidence"]` is None
data["confidence"].lower()

# RIGHT
(data.get("confidence") or "").lower()
```

## Audit Command

Grep for unguarded patterns across an orchestrator:

```bash
grep -nE "\.get\(['\"][a-z_]+['\"],\s*['\"]['\"]\)\.(lower|strip|upper)" *.sh *.py
grep -nE "\[['\"][a-z_]+['\"]\]\.(lower|strip|upper)" *.sh *.py
```

The second pattern catches direct dict access (`row["decision"].lower()`) which crashes if the field is missing AND if the field is None.

## When You Can Skip the Guard

Only when you've **just written the value** in this same function with a guaranteed non-None default. Examples:

```python
# Safe — we just normalized it
row["decision"] = (row.get("decision") or "").lower()
# now row["decision"].lower() is fine, BUT it's also redundant
```

Generally just always use the guard. The cost is two characters; the alternative is a 3 AM crash.
