# Record-status sweep — 2026-09-06

**Read-only.** No writes were made to Zotero, the methodology docs, or the corpus in this pass, per
the deferred sweep's instructions. This report and the per-item JSONs under `slr-tools/stage6/rss/`
are the deliverable; acting on the findings is a separate, authorized batch.

**Scope:** the 106-item lit-review working set from `slr-tools/stage6/worklist.json` (verified count:
106, matching `Handoffs/Dissertation_LitReview_Handoff_2026-09-04.md` §2). Screened-out pool items are
out of scope, per the spec.

**Method:** OpenAlex (DOI lookup where the Zotero record carries one, else a title search) +
Crossref `relation`/`update-to` for every item with a resolvable DOI, cross-checked against Scite
`editorialNotices` (queried by DOI for 85 items, by title for the remaining 21 — 17 matched), and
papersflow for the handful OpenAlex/Scite could not place. Tooling: `slr-tools/stage6/
rss_openalex_crossref.py` (batches of 10, checkpointed under `checkpoints/rss_batch_NNN.json`,
resumable) + `rss_finalize.py` (merges in the Scite/papersflow/Crossref-bibliographic-search results
gathered interactively, since those MCP tools aren't scriptable). One JSON per item at
`rss/per_item/<KEY>.json` (raw source data) and `rss/verdicts/<KEY>.json` (classified verdict) —
re-run any single item from these without repeating the whole sweep.

**Coverage caveat.** OpenAlex/Crossref/Scite/papersflow are external indexes with their own lag —
this sweep reports what those indexes show as of 2026-09-06, not certainty. 3 of 106 items (§6) had
no usable record in any of the four sources checked.

---

## 1. Retractions, corrections, expressions of concern — **none found**

**Checked:** OpenAlex `is_retracted` for all 106 items with a resolved OpenAlex record (98 of 106);
Scite `editorialNotices` for 102 of 106 (85 by DOI, 17 more by title search); papersflow
`isRetracted` for 1 more (DJMBHHZN). **Zero retractions, corrections, or expressions of concern
surfaced anywhere in the corpus.** The 3 items with no coverage from any source are §6
(`RPHK78A9`, `XH58CVEM`, `XJAXB98T`) — none of the three carries any indication of a problem
either; there is simply no external record to check against yet.

This is a meaningfully wider check than the corpus previously had: `Citegeist.isRetracted` (the
existing in-library signal) covers only 23 of 79 Light Read papers. This sweep's OpenAlex pass alone
covers 98 of 106, and the Scite pass covers 102 of 106 independently.

---

## 2. Action-required table (most consequential first)

| Key | Short cite | What changed | Evidence | Title changed? | Recommended action |
|---|---|---|---|---|---|
| `UDVHQ5HR` | Jin & Chen | **Discrepancy**: live library state contradicts `Post_Accept_Closeout.md` §B12 | See §3 | n/a | **Flag for Opus/arbiter** — reconcile §B12, decide on tag-pair lineage |
| `3Z45M3V3` | Fu et al. | Preprint → **ACM TOSEM 2025**, DOI `10.1145/3716848`, 2025-10-06 | Crossref bibliographic search + Scite (no notices) | No | Metadata-only update (§4) |
| `I6FZ5GD2` | Wang (Junpeng) et al. | Preprint → **IEEE TVCG 2026** (journal), DOI `10.1109/tvcg.2026.3694444` | OpenAlex + Scite | No | Metadata-only + light content spot-check (§4) |
| `A6ZE2A26` | Ullah et al. | Preprint → **IEEE ICSC 2026**, DOI `10.1109/icsc67292.2026.00039` | Scite title search | No | Metadata-only update (§4) |
| `MFSZPSPU` | Shi et al. | Preprint → published workshop paper, DOI `10.1145/3786175.3788348` | OpenAlex + Scite | No | Metadata-only update (§4) |
| `Z56N5GNP` | Islam et al. (MapCoder) | Preprint → **ACL 2024**, DOI `10.18653/v1/2024.acl-long.269` | Crossref bibliographic search | No | Metadata-only update (§4) |
| `7V7SRG43` | Tang et al. (CodeAgent) | Preprint → **EMNLP 2024**, DOI `10.18653/v1/2024.emnlp-main.632` | OpenAlex + Scite | No | Metadata-only update (§4) |
| `74GE3TF7`, `REZGA5WF`, `SHK6KAX6`, `UIXCRBQX` | Minh et al.; He et al.; Ghammam et al.; Ferdous et al. | Preprint → **MSR '26** (4 papers, same venue) | OpenAlex + Scite | No | Metadata-only update (§4) |
| `5DI9B43K` | Sistla et al. | Preprint → ACM SIGPLAN PAE Workshop 2026 | OpenAlex + Scite | No | Metadata-only update (§4) |
| `TJH7QFAX` | Borg et al. | Preprint → AIware/FMSE 2026 | OpenAlex + Scite | No | Metadata-only update (§4) |
| `ZUM76CCG` | Otten et al. | Preprint → IEEE SysCon 2026 | OpenAlex + Scite | No | Metadata-only update (§4) |
| `E95T8E88` | Watanabe et al. | Preprint → published (MSR '26 companion), DOI `10.1145/3793302.3793591` | Scite title search | No | Metadata-only update (§4) |
| `T72TU8B5` | Shukla et al. (Hedwig) | Preprint → published, DOI `10.1145/3786335.3813223` | Scite title search | No | Metadata-only update (§4) |
| `F2C2DWSI` | Xu et al. | Possible SSRN title/claim softening — not a confirmed publication change | OpenAlex (indexed title differs from local) | Ambiguous | Manual check against current SSRN page (§5) |
| `RPHK78A9` | Kim & Yegge (book) | No external record found under any source | — | n/a | Could not determine (§6) |
| `XH58CVEM` | (author metadata missing) | No DOI/URL/venue on file; no external record found | — | n/a | Could not determine (§6) — record itself needs a source URL |
| `XJAXB98T` | Yang et al. | Live arXiv preprint, too recent to be indexed anywhere yet | Local URL only | n/a | Could not determine (§6) — recheck next sweep |

15 of the 17 flagged rows are the confirmed preprint→published transitions (§4); all preserved their
title, so per the sweep's working prior (title-unchanged → copy-editing) none blocks synthesis
writing on its own — except `I6FZ5GD2`, flagged for a light spot-check because journal expansions of
visualization papers sometimes add substantial material beyond copy-editing.

---

## 3. The `UDVHQ5HR` / `A5WDGC7J` discrepancy (flagged for Opus/arbiter — do not reconcile in this pass)

`Post_Accept_Closeout.md` §B12 (2026-08-29) describes the Jin & Chen preprint→journal consolidation
as: preprint `UDVHQ5HR` tagged `superseded-by:A5WDGC7J`, journal record living at `A5WDGC7J`, with
`A5WDGC7J`'s placement into a `04-Superseded` collection **still open** (two exist, no arbiter call
yet on which).

**Live Zotero state (checked 2026-09-06) is different, and further along:**
- `UDVHQ5HR` is now itself the **surviving** record: `itemType: journalArticle`, DOI
  `10.1007/s10515-026-00638-5` (Automated Software Engineering, 2026-06-26), title "Are LLMs reliable
  code reviewers? systematic overcorrection in requirement conformance judgement" — the **journal**
  title, not the preprint's. It carries `orig-type:preprint`, `orig-date:2026`,
  `orig-title:Uncovering systematic failures of LLMs in verifying code against natural language
  specifications` (the preprint's title), and an `extra` note: `merged-from: A5WDGC7J (2026-08-29,
  preprint+journal one-record-per-study)`.
- `A5WDGC7J` still exists as a Zotero record with identical title/DOI/date to `UDVHQ5HR`, but is
  **soft-deleted** (`data.deleted: 1`) — i.e., trashed, not merely tagged superseded. Its own
  `data.collections` list still shows it as a member of `WVZFNSEC` (01-Primary), `4PE2T47Q`
  (03-Queue), and `XPPEXKBN` (04-Validation Apparatus) — three of the six in-scope collections —
  **but Zotero's live collection-item listings correctly exclude it** because it's trashed; this is
  why `build_worklist.py`'s 106-item pull (which queries live collections, not raw item records)
  never picked it up, and why the working set is legitimately 106, not 107.
- `UDVHQ5HR.data.relations.dc:replaces` = `[HTIV4UNJ, A5WDGC7J]` — Zotero's **native** relation field,
  not the project's usual tag-pair convention (`superseded-by:`/`supersedes:`), which is what every
  *other* superseded record in this corpus uses (e.g. `6ZW9QNQH` carries both
  `superseded-by:S8GHSDJM` and `supersedes:JPZCCBRW`/`S8GHSDJM`; `ZGST9CY6` documents its supersession
  in the `extra` field with explicit attachment labels).

**What needs a human/Opus call, not mine:**
1. §B12 is stale relative to the live library and should be corrected or superseded — the consolidation
   direction it describes (preprint keeps the tag, journal is the new record) is the *opposite* of
   what actually happened (journal absorbed the preprint's record in place).
2. Whether the native `dc:replaces` relation is an accepted substitute for the tag-pair convention
   here, or whether `supersedes:A5WDGC7J` should be added to `UDVHQ5HR` for consistency with how
   every other superseded record in this corpus is tracked and queried (the `superseded`/`trace`
   commands in the `zotero` skill CLI key off the tag pair, not the native relation).

No retraction, corruption, or content risk is implicated — this is purely a provenance-bookkeeping
discrepancy. I have not touched either record.

---

## 4. Metadata-only updates — title unchanged, safe to update in place (15 items)

All 15 below are **preprint → published** transitions where the published title matches the local
Zotero title (case/punctuation differences only — confirmed by both a similarity check and manual
review of each pair). Per the sweep's working prior (the two worked cases in
`Selection_Criteria_By_Phase.md`), title-unchanged transitions are expected to be copy-editing only,
so none of these blocks synthesis writing. Full DOI/venue/date detail for each is in §2's table and
the per-item JSONs (`rss/verdicts/<KEY>.json`).

Convention to apply later (not executed here, per the sweep's read-only scope): add/replace the DOI,
update `itemType`/`date` to the published form, and add `orig-type:preprint` /
`orig-date:<original date>` lineage tags — the same pattern already used for `ZGST9CY6` (Zhu) and
`UDVHQ5HR` (Jin).

Three of these fifteen — `MFSZPSPU`, `A6ZE2A26`, `I6FZ5GD2` — are also three of the four
`Post_Accept_Closeout.md` §B7 "partially tagged" Accept-band papers. When that adjudication pass
reaches them, it should work from the **published** text identified here, not the preprint the panel
originally tagged against.

Two of the fifteen (`74GE3TF7`, `Z56N5GNP`) carry no `s3:human:*` tag — `Z56N5GNP` sits only in
`03 - Queue`, i.e. it hasn't been through title/abstract confirmation yet; that's expected for a
Queue item and not a sweep finding.

---

## 5. Version drift flagged for manual check (1 item)

**`F2C2DWSI`** (Xu, Medappa & Tunç) — the local Zotero title is *"AI-Assisted Programming Decreases
the Productivity of Experienced Developers by Increasing the Technical Debt and Maintenance Burden"*.
OpenAlex's indexed version of the same SSRN DOI (`10.2139/ssrn.5521379`) reads *"AI-assisted
Programming **May Decrease** the Productivity of Experienced Developers by Increasing **Maintenance
Burden**"* — a hedged claim, with "the Technical Debt and" dropped. Crossref shows `type:
posted-content` only (still unpublished — no journal/conference placement found). SSRN doesn't expose
abstract-page revision numbers via Crossref or OpenAlex, so this sweep **cannot confirm** whether this
is a genuine authors'-revision softening the causal claim or a metadata artifact on one side. **Not a
confirmed change** — flagged so the current SSRN abstract page gets checked before the title or its
causal claim is quoted verbatim in the chapter.

---

## 6. Could not determine (3 items)

- **`RPHK78A9`** — Kim & Yegge, *Vibe Coding* (IT Revolution trade book). No DOI on file. The local
  record's stored URL is an OpenAlex id (`W7114300968`) that now returns 404 (stale/merged id in
  OpenAlex). Not found under this title in OpenAlex, Scite, or papersflow. Retraction-tracking doesn't
  meaningfully apply to a trade book; recommend refreshing the dead OpenAlex link at the next
  metadata pass, but there is no evidence of any status change.
- **`XH58CVEM`** — *"How to review code written by AI"*. `itemType: journalArticle` but the record
  carries **no DOI, no URL, no publicationTitle**, and only a bare year (2025) — no month/day. Not
  found under this title in OpenAlex, Scite (title search), or papersflow. The record itself lacks
  enough identifying metadata to check externally; the shape (generic title, no venue, no DOI) is
  consistent with mis-typed grey literature (a blog/newsletter post) rather than a journal article —
  worth Scott's eye before the next sweep, ideally with a source URL attached.
- **`XJAXB98T`** — *"Beyond banning AI: a first look at GenAI governance in open source software
  communities"*. Has a live arXiv URL (`arxiv.org/abs/2603.26487`, posted 2026-03-27) but is too
  recent (< 6 months old at sweep time) to be indexed by OpenAlex, Scite, or papersflow yet. No
  evidence of retraction or version drift either way — simply not yet indexed. Recommend re-checking
  at the next sweep.

---

## 7. No change — confirmed still current (86 items)

86 of 106 items matched cleanly against at least one external source (OpenAlex for 81 by DOI or
title search, Scite-only for 5 more — `5BAZZWHG`, `9MV2IVNU`, `GAD5Z8PV`, `QI8246A3`, `WPWF7A32`, all
not yet OpenAlex-indexed but found via Scite title search) with matching type/venue/date and **no**
editorial notices. This includes:

- **6 items confirmed still preprint-only, no transition**: `G3FF4MDW` (AgentCoder), `RNDPW7VA`
  (Bowman et al., *Measuring Progress on Scalable Oversight*), `GGKFBJKH` (Du et al., multi-agent
  debate), `NRVQT89E` (McAleese et al., *LLM Critics Help Catch LLM Bugs* — also a §B7 partially-tagged
  item, but this sweep found no published version to switch to), `UB2EVUFU` (TheBotCompany — local
  title is a truncated form dropping the "TheBotCompany:" lead, and the local DOI field is empty
  though `10.48550/arxiv.2603.25928` resolves cleanly — a metadata-backfill opportunity, not a status
  change), and the 5 Scite-only items above.
- **1 item resolved via papersflow**: `DJMBHHZN` (MOSAICO), already at its terminal venue (CEUR
  Workshop Proceedings, Vol-4050, paper 07) — no further "publication" expected of a workshop paper
  already in CEUR-WS.
- **4 items with the known free-text `date` defect**, re-verified but **not fixed** per the sweep's
  instructions: `6ZW9QNQH` (`"October 9, 2025"`), `PPMTM4DG` (`"Dec. 2024"`), `TW4I6DU6`
  (`"June 5, 2024"`), `XK3P9C96` (`"April 13, 2026"`). All four matched their OpenAlex record exactly
  on title/type/date-family with no retraction — the *content* of these records is fine; only the
  date-field format is broken, exactly as previously documented in
  `Handoffs/Dissertation_LitReview_Handoff_2026-09-04.md` §7.
- The remaining ~75 items matched with no signal of any kind — full detail per item in
  `rss/verdicts/<KEY>.json`.

Note: `DN9R4PDQ` (Li et al.), the worked example cited in `Selection_Criteria_By_Phase.md` for the
title-changed case, is **not a member of the 106-item working set** and was correctly out of scope
for this sweep — it was already handled at the time that methodology section was written.

---

## 8. Re-extraction queue — items where quoting the held text is unsafe

**Empty.** None of the 106 items showed a *title change* at publication in this sweep — the loudest
signal the methodology doc identifies for "re-extract before quoting." All 15 preprint→published
transitions in §4 preserved their title exactly (case/punctuation only), which under the sweep's
working prior means copy-editing, not substantive revision. The one item with a **possible** wording
change (`F2C2DWSI`, §5) is flagged for a manual check rather than placed in this queue, since the
change (if real) is on a still-unpublished SSRN preprint, not a publication transition, and this
sweep could not confirm it's a genuine revision rather than a metadata artifact.

This is a reportable structural result, not just an absence of findings: it means the DN9R4PDQ
(Li)-style risk — a paper whose relevant framing appears only in a later, retitled version — did not
recur elsewhere in the surviving 106-item corpus as of 2026-09-06.

---

## 9. Counts (honest accounting)

| Bucket | Count |
|---|---|
| Total items swept | 106 |
| Retractions / corrections / concerns | 0 |
| Preprint → published (title unchanged, metadata-only) | 15 |
| Version drift flagged (unconfirmed) | 1 |
| Discrepancy flagged for Opus/arbiter | 1 |
| Could not determine | 3 |
| No change (confirmed current) | 86 |
| **Sum** | **106** |

No corpus count is inflated anywhere above — the `UDVHQ5HR`/`A5WDGC7J` pair is one study represented
by one live record (§3), consistent with the one-record-per-study rule, and none of the 15
preprint→published items adds a second record; they are metadata corrections to the existing one.
