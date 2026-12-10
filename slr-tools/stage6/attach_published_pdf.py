#!/usr/bin/env python3
"""Fetch a published PDF from a URL, attach it to a Zotero item, generate a TXT
sibling via pdftotext, and (optionally) delete named old attachments ("disconnect
the older docs" -- the new dedupe-in-Zotero convention, no more keep-both).

Env: ZOTERO_API_KEY_RW, ZOTERO_LIBRARY_ID, ZOTERO_LIBRARY_TYPE=group.
Requires pdftotext (poppler) on PATH.
"""
import argparse, hashlib, json, os, subprocess, sys, tempfile, time, urllib.parse, urllib.request, urllib.error
from pathlib import Path

KEY = os.environ["ZOTERO_API_KEY_RW"]
LIB = os.environ["ZOTERO_LIBRARY_ID"]
TYPE = "group"  # this project's library is always the group (6505702) -- ZOTERO_LIBRARY_TYPE in the
                # shell env is stale ("user") and must not be trusted here
BASE = f"https://api.zotero.org/{'groups' if TYPE == 'group' else 'users'}/{LIB}"
H = {"Zotero-API-Key": KEY, "Zotero-API-Version": "3"}


def api(method, path, data=None, headers=None):
    hs = dict(H)
    if headers:
        hs.update(headers)
    body = data
    if isinstance(data, (dict, list)):
        body = json.dumps(data).encode()
        hs["Content-Type"] = "application/json"
    req = urllib.request.Request(f"{BASE}{path}", data=body, headers=hs, method=method)
    for a in range(5):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                raw = r.read()
                return json.loads(raw) if raw else None
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503):
                time.sleep(int(e.headers.get("Retry-After", "3")) + a)
                continue
            raise


def upload_file(parent, filename, data, content_type, title):
    res = api("POST", "/items", [{"itemType": "attachment", "parentItem": parent, "linkMode": "imported_file",
                                   "title": title, "filename": filename, "contentType": content_type,
                                   **({"charset": "utf-8"} if content_type == "text/plain" else {})}])
    akey = res["successful"]["0"]["key"]
    try:
        md5 = hashlib.md5(data).hexdigest()
        mtime = int(time.time() * 1000)
        form = f"md5={md5}&filename={urllib.parse.quote(filename)}&filesize={len(data)}&mtime={mtime}&params=1"
        auth = api("POST", f"/items/{akey}/file", form.encode(),
                    {"Content-Type": "application/x-www-form-urlencoded", "If-None-Match": "*"})
        if auth.get("exists"):
            return akey, "exists"
        b = "----ZoteroPubUpload7MA4YWxkTrZu0gW"
        parts = []
        for name, val in auth["params"].items():
            parts.append(f'--{b}\r\nContent-Disposition: form-data; name="{name}"\r\n\r\n{val}\r\n'.encode())
        parts.append(f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="{filename}"\r\n'
                     f'Content-Type: {content_type}\r\n\r\n'.encode() + data + b"\r\n")
        parts.append(f"--{b}--\r\n".encode())
        urllib.request.urlopen(urllib.request.Request(
            auth["url"], data=b"".join(parts),
            headers={"Content-Type": f"multipart/form-data; boundary={b}"}, method="POST"), timeout=180).read()
        api("POST", f"/items/{akey}/file", (f"upload={auth['uploadKey']}").encode(),
            {"Content-Type": "application/x-www-form-urlencoded", "If-None-Match": "*"})
        return akey, "uploaded"
    except Exception:
        try:
            v = api("GET", f"/items/{akey}")["version"]
            api("DELETE", f"/items/{akey}", headers={"If-Unmodified-Since-Version": str(v)})
        except Exception:
            pass
        raise


def delete_item(akey):
    v = api("GET", f"/items/{akey}")["version"]
    api("DELETE", f"/items/{akey}", headers={"If-Unmodified-Since-Version": str(v)})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--parent", required=True)
    ap.add_argument("--pdf-url")
    ap.add_argument("--pdf-file", help="local path to an already-downloaded PDF, alternative to --pdf-url")
    ap.add_argument("--filename", required=True, help="filename for the new PDF (no extension games -- must end .pdf)")
    ap.add_argument("--title", default="Published PDF")
    ap.add_argument("--disconnect", nargs="*", default=[], help="attachment keys to delete once the new PDF+TXT are up")
    ap.add_argument("--commit", action="store_true")
    a = ap.parse_args()

    if not a.pdf_url and not a.pdf_file:
        sys.exit("need --pdf-url or --pdf-file")
    if a.pdf_file:
        print(f"Reading local file {a.pdf_file} ...")
        pdf_bytes = Path(a.pdf_file).read_bytes()
    else:
        print(f"Fetching {a.pdf_url} ...")
        req = urllib.request.Request(a.pdf_url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            pdf_bytes = r.read()
    print(f"  {len(pdf_bytes)} bytes, content-type would be application/pdf")
    if not pdf_bytes.startswith(b"%PDF"):
        sys.exit("ERROR: downloaded content does not start with %PDF -- aborting")

    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tf:
        tf.write(pdf_bytes)
        pp = tf.name
    tp = pp[:-4] + ".txt"
    subprocess.run(["pdftotext", "-enc", "UTF-8", pp, tp], check=True, timeout=120)
    txt_bytes = Path(tp).read_bytes()
    os.unlink(pp)
    os.unlink(tp)
    print(f"  extracted TXT: {len(txt_bytes)} bytes" + (" WARN-tiny" if len(txt_bytes) < 200 else ""))

    txt_filename = a.filename.rsplit(".", 1)[0] + ".txt"

    if not a.commit:
        print(f"[dry-run] would upload PDF '{a.filename}' ({len(pdf_bytes)}b) and TXT '{txt_filename}' ({len(txt_bytes)}b) to parent {a.parent}")
        if a.disconnect:
            print(f"[dry-run] would delete attachments: {a.disconnect}")
        return

    pdf_key, how1 = upload_file(a.parent, a.filename, pdf_bytes, "application/pdf", a.title)
    print(f"  PDF attachment {pdf_key} ({how1})")
    time.sleep(0.3)
    txt_key, how2 = upload_file(a.parent, txt_filename, txt_bytes, "text/plain", txt_filename)
    print(f"  TXT attachment {txt_key} ({how2})")

    for akey in a.disconnect:
        time.sleep(0.3)
        delete_item(akey)
        print(f"  deleted old attachment {akey}")


if __name__ == "__main__":
    main()
