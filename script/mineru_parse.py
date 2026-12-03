"""Convert local PDFs via MinerU v4. Requires Python 3.9+ and requests.

Batch manifests are JSON arrays of {"pdf": "relative/to/manifest.pdf",
"dir_name": "2025-TCOM-Short-Topic"}. Re-running skips verified archives.
Use --resume-batch with the same inputs to retrieve an already uploaded batch.
"""
from contextlib import nullcontext
import argparse
import hashlib
import json
import re
import shutil
import sys
import tempfile
import time
import zipfile
from pathlib import Path
from urllib.parse import urlsplit

import requests

API = "https://mineru.net/api/v4"
REPO = Path(__file__).resolve().parent.parent
SLUG = re.compile(r"[0-9]{4}-[A-Za-z0-9]+(?:-[A-Za-z0-9]+)+")
RETRY_STATUS = {408, 429, 500, 502, 503, 504}


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def request(method, url, *, upload=None, download=None, **kwargs):
    """Retry network failures without logging signed URLs, keys, or response bodies."""
    if urlsplit(url).scheme != "https":
        raise ValueError("Expected an HTTPS URL")
    for attempt in range(4):
        try:
            with (upload.open("rb") if upload else nullcontext()) as src:
                with requests.request(method, url, data=src, timeout=(15, 120),
                                      stream=download is not None, allow_redirects=False,
                                      **kwargs) as response:
                    status = response.status_code
                    if 200 <= status < 300:
                        if download:
                            with download.open("wb") as out:
                                for chunk in response.iter_content(1024 * 1024):
                                    out.write(chunk)
                        elif not upload:
                            result = response.json()
                            if result.get("code") != 0:
                                code = result.get("code")
                                safe_code = code if isinstance(code, int) else "unknown"
                                raise RuntimeError(f"MinerU API error {safe_code}")
                            return result["data"]
                        return
                    if status not in RETRY_STATUS:
                        raise RuntimeError(f"{method} failed: HTTP {status}")
                    reason = f"HTTP {status}"
        except requests.RequestException as error:
            reason = type(error).__name__
        if attempt < 3:
            time.sleep(2 ** (attempt + 1))
    raise RuntimeError(f"{method} failed after retries ({reason})")


def inputs(args):
    if args.manifest:
        if args.dir_name:
            raise ValueError("--dir-name is for single-PDF mode")
        records = json.loads(args.manifest.read_text(encoding="utf-8"))
        if not isinstance(records, list) or not records:
            raise ValueError("Expected a nonempty JSON list")
        base = args.manifest.parent
    else:
        records = [{"pdf": args.pdf, "dir_name": args.dir_name}]
        base = Path.cwd()
    jobs = {}
    for row in records:
        name = row["dir_name"]
        if not name or not SLUG.fullmatch(name) or name in jobs:
            raise ValueError("Expected unique YYYY-VENUE-Short-Topic directory names")
        pdf = (base / row["pdf"]).resolve(strict=True)
        if pdf.suffix.lower() != ".pdf":
            raise ValueError(f"{name}: expected a PDF")
        with pdf.open("rb") as f:
            if b"%PDF-" not in f.read(1024):
                raise ValueError(f"{name}: missing PDF header")
        jobs[name] = (pdf, sha256(pdf))
    return jobs


def already_archived(directory, digest):
    if not directory.exists():
        return False
    if (directory.is_dir() and {p.name for p in directory.iterdir()} == {"full.md", "source.pdf"}
            and sha256(directory / "source.pdf") == digest
            and (directory / "full.md").read_text(encoding="utf-8").strip()):
        return True
    raise ValueError(f"{directory.name}: existing directory conflicts with input; inspect it first")


def publish(url, directory, pdf, digest):
    # Stage on the output filesystem. A failed download never becomes a reference.
    with tempfile.TemporaryDirectory(dir=directory.parent) as temp:
        stage = Path(temp)
        archive = stage / "result.zip"
        request("GET", url, download=archive)
        with zipfile.ZipFile(archive) as zf:
            markdown = [i for i in zf.infolist() if i.filename.lower().endswith(".md")]
            primary = [i for i in markdown if Path(i.filename).name == "full.md"]
            choices = primary or markdown
            if len(choices) != 1:
                raise ValueError("Archive has no unique primary Markdown file")
            content = zf.read(choices[0])
            if not content.decode("utf-8-sig").strip():
                raise ValueError("Empty Markdown")
        ready = stage / "ready"
        ready.mkdir()
        (ready / "full.md").write_bytes(content)
        shutil.copyfile(pdf, ready / "source.pdf")
        if sha256(ready / "source.pdf") != digest:
            raise ValueError("PDF changed during conversion")
        if not already_archived(directory, digest):
            ready.rename(directory)
    return len(content)


def run(args):
    jobs = inputs(args)
    root = args.output_root.resolve()
    root.mkdir(parents=True, exist_ok=True)
    pending = {name: pair for name, pair in jobs.items()
               if not already_archived(root / name, pair[1])}
    if not pending:
        print(f"Verified {len(jobs)} existing archives.")
        return 0
    key = args.api_key_file.read_text(encoding="utf-8-sig").strip()
    if not key or any(c.isspace() for c in key):
        raise ValueError("Expected a key file containing one token")
    headers = {"Authorization": "Bearer " + key}
    # ASCII filenames and content-bound IDs work even when source names are non-ASCII.
    ids = {hashlib.sha256((name + digest).encode()).hexdigest(): name
           for name, (_, digest) in pending.items()}
    if args.resume_batch:
        batch = args.resume_batch
    else:
        if len(pending) > 50:
            raise ValueError("Split manifests larger than 50 pending PDFs into batches")
        files = [{"name": name + ".pdf", "data_id": ident, "is_ocr": args.ocr} for ident, name in ids.items()]
        info = request("POST", API + "/file-urls/batch", headers=headers,
                       json={"files": files, "model_version": args.model, "language": "en",
                             "enable_formula": True, "enable_table": True})
        batch = info["batch_id"]
        urls = info["file_urls"]
        if len(urls) != len(files):
            raise RuntimeError("Unexpected number of upload URLs")
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,128}", batch):
        raise ValueError("Invalid batch ID")
    print(f"Batch {batch}", flush=True)
    failed = {}
    if not args.resume_batch:
        for name, url in zip(list(pending), urls):
            try:
                request("PUT", url, upload=pending[name][0])
                print(f"Uploaded {name}", flush=True)
            except (RuntimeError, OSError, ValueError) as error:
                failed[name] = str(error)
                del pending[name]
    deadline = time.monotonic() + args.timeout
    last_status = None
    while pending and time.monotonic() < deadline:
        info = request("GET", API + "/extract-results/batch/" + batch, headers=headers)
        states = {}
        for item in info["extract_result"]:
            name = ids.get(item.get("data_id"))
            if name not in pending:
                continue
            state = item["state"]
            states[state] = states.get(state, 0) + 1
            if state == "failed":
                failed[name] = "MinerU reported failed"
            elif state == "done":
                try:
                    size = publish(item["full_zip_url"], root / name, *pending[name])
                    print(f"Saved {name}: {size} bytes", flush=True)
                except (OSError, ValueError, RuntimeError, zipfile.BadZipFile) as error:
                    failed[name] = str(error)
            else:
                continue
            del pending[name]
        if states != last_status:
            print(f"States {states}; awaiting {len(pending)}", flush=True)
            last_status = states
        if pending:
            time.sleep(min(args.poll_interval, max(0, deadline - time.monotonic())))
    for name in pending:
        failed[name] = "Polling timeout (resume with the batch ID)"
    for name, reason in failed.items():
        print(f"Failed {name}: {reason}", file=sys.stderr)
    return int(bool(failed))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--api-key-file", required=True, type=Path)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--pdf", type=Path)
    mode.add_argument("--manifest", type=Path)
    parser.add_argument("--model", choices=["vlm", "pipeline"], default="vlm")
    parser.add_argument("--ocr", action="store_true", help="Request OCR for the uploaded PDFs")
    parser.add_argument("--dir-name")
    parser.add_argument("--output-root", type=Path, default=REPO / "reference")
    parser.add_argument("--resume-batch")
    parser.add_argument("--timeout", type=int, default=3600, help="Polling deadline in seconds")
    parser.add_argument("--poll-interval", type=int, default=12)
    options = parser.parse_args()
    if options.timeout <= 0 or options.poll_interval <= 0:
        parser.error("Timeout and poll interval must be positive")
    try:
        sys.exit(run(options))
    except (ValueError, OSError, RuntimeError, KeyError, TypeError) as exc:
        sys.exit(f"Conversion stopped: {exc}")
