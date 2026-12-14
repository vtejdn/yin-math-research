#!/usr/bin/env python3
"""Helper CLI for Hexagon (https://hexagonmath.org) API v1.

Supports anonymous public reads, reproducible TeX source packaging, and
bearer-authenticated submission/preview operations using the account-issued
`submissions:write` credential stored in `profiles/Yin/secrets/hexagon-token`.

Security and workflow boundaries:
- Never prints, logs, or echoes the bearer token.
- Never attempts browser-session-only operations (ORCID login, deleting staged
  uploads, withdrawal, post-publication arXiv/formalization/tag updates).
- Guards `commit` behind an explicit `--confirm-permanent-id <draftId>` check
  so irreversible identifier allocation requires deliberate confirmation.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path
from typing import Any

DEFAULT_BASE_URL = "https://hexagonmath.org"
DEFAULT_PART_SIZE = 5 * 1024 * 1024  # 5 MiB fallback if API omits partSizeBytes
USER_AGENT = "yin-math-research-hexagon-cli/1.0"

# Extensions included when packaging a LaTeX paper directory.
ALLOWED_TEX_EXTENSIONS = {
    ".tex",
    ".bib",
    ".bst",
    ".sty",
    ".cls",
    ".def",
    ".cfg",
    ".pdf",
    ".png",
    ".jpg",
    ".jpeg",
    ".eps",
    ".svg",
}

# Extensions accepted by Hexagon under anc/ (per OpenAPI UploadRequest).
ALLOWED_ANC_EXTENSIONS = {
    ".json",
    ".jsonl",
    ".csv",
    ".tsv",
    ".yaml",
    ".yml",
    ".log",
    ".py",
    ".sage",
    ".gp",
    ".m2",
    ".magma",
    ".gap",
    ".txt",
    ".md",
}

EXCLUDED_NAMES = {
    "main.pdf",
    "readme.md",
    "review.md",
    "revisions.md",
    ".ds_store",
    "thumbs.db",
}

EXCLUDED_DIRS = {
    ".git",
    ".tmp",
    "build",
    "__pycache__",
    "secrets",
}


def find_repo_root() -> Path:
    """Locate the repository root relative to this script without hardcoding."""
    here = Path(__file__).resolve()
    for parent in [here.parent, *here.parents]:
        if (parent / ".git").exists() or (parent / "profiles" / "Yin").is_dir():
            return parent
    return Path.cwd()


def default_token_path() -> Path:
    return find_repo_root() / "profiles" / "Yin" / "secrets" / "hexagon-token"


def load_token(token_file: str | None) -> str:
    """Load the Hexagon bearer token from env or private secrets file.

    Supports raw token text, `KEY=VALUE` lines, or JSON objects containing a
    `token` / `bearer` / `access_token` field. Never echoes the secret.
    """
    env_tok = os.environ.get("HEXAGON_TOKEN", "").strip()
    if env_tok and token_file is None:
        return _strip_bearer_prefix(env_tok)

    path = Path(token_file) if token_file else default_token_path()
    if not path.is_file():
        raise SystemExit(
            f"Error: Hexagon token file not found at {path}. "
            "Set HEXAGON_TOKEN or pass --token-file."
        )

    raw = path.read_text(encoding="utf-8").strip()
    if not raw:
        raise SystemExit(f"Error: Hexagon token file {path} is empty.")

    if raw.startswith("{"):
        try:
            obj = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise SystemExit(f"Error: invalid JSON in token file {path}: {exc}") from None
        for key in ("token", "bearer", "access_token", "hexagon_token", "HEXAGON_TOKEN"):
            val = obj.get(key)
            if isinstance(val, str) and val.strip():
                return _strip_bearer_prefix(val.strip())
        raise SystemExit(f"Error: no token field found in JSON file {path}.")

    for line in raw.splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        if "=" in s and not s.startswith("Bearer "):
            k, v = s.split("=", 1)
            if k.strip().lower() in {"token", "bearer", "hexagon_token", "access_token", "api_token"}:
                v = v.strip().strip('"').strip("'")
                if v:
                    return _strip_bearer_prefix(v)
        return _strip_bearer_prefix(s)

    raise SystemExit(f"Error: no usable token line found in {path}.")


def _strip_bearer_prefix(value: str) -> str:
    if value.lower().startswith("bearer "):
        return value[7:].strip()
    return value


def api_request(
    base_url: str,
    method: str,
    path: str,
    *,
    token: str | None = None,
    json_body: Any = None,
    raw_body: bytes | None = None,
    content_type: str | None = None,
    extra_headers: dict[str, str] | None = None,
    query: dict[str, Any] | None = None,
    expect_binary: bool = False,
    timeout: int = 60,
) -> tuple[int, Any]:
    """Perform an HTTP request against Hexagon and return (status, payload)."""
    url = base_url.rstrip("/") + path
    if query:
        filtered = {k: v for k, v in query.items() if v is not None}
        if filtered:
            url += "?" + urllib.parse.urlencode(filtered, doseq=True)

    headers: dict[str, str] = {"User-Agent": USER_AGENT}
    if token is not None:
        headers["Authorization"] = f"Bearer {token}"
    if extra_headers:
        headers.update(extra_headers)

    data: bytes | None = None
    if json_body is not None:
        data = json.dumps(json_body).encode("utf-8")
        headers.setdefault("Content-Type", "application/json")
    elif raw_body is not None:
        data = raw_body
        if content_type:
            headers["Content-Type"] = content_type

    req = urllib.request.Request(url, data=data, headers=headers, method=method.upper())
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read()
            if expect_binary:
                return resp.status, body
            ct = resp.headers.get("Content-Type", "")
            text = body.decode("utf-8", errors="replace")
            if "json" in ct or text.lstrip().startswith(("{", "[")):
                try:
                    return resp.status, json.loads(text)
                except json.JSONDecodeError:
                    return resp.status, text
            return resp.status, text
    except urllib.error.HTTPError as exc:
        err_bytes = exc.read()
        err_text = err_bytes.decode("utf-8", errors="replace")
        try:
            err_obj = json.loads(err_text)
            detail = json.dumps(err_obj, indent=2, ensure_ascii=False)
        except json.JSONDecodeError:
            detail = err_text[:1000]
        raise SystemExit(f"HTTP {exc.code} {method.upper()} {path}:\n{detail}") from None
    except urllib.error.URLError as exc:
        raise SystemExit(f"Network error on {method.upper()} {path}: {exc.reason}") from None


def print_result(status: int, payload: Any) -> None:
    if isinstance(payload, (dict, list)):
        print(json.dumps({"status": status, "data": payload}, indent=2, ensure_ascii=False))
    else:
        print(f"HTTP {status}\n{payload}")


def cmd_subjects(args: argparse.Namespace) -> None:
    status, data = api_request(args.base_url, "GET", "/api/v1/subjects")
    if args.primary_only and isinstance(data, dict):
        items = data.get("subjects") or data.get("items")
        if isinstance(items, list):
            data = {**data, "subjects": [x for x in items if isinstance(x, dict) and x.get("primaryEligible")]}
    print_result(status, data)


def cmd_msc(args: argparse.Namespace) -> None:
    query: dict[str, Any] = {"q": args.query}
    if args.assignable:
        query["scope"] = "assignable"
    status, data = api_request(args.base_url, "GET", "/api/v1/msc", query=query)
    print_result(status, data)


def cmd_work(args: argparse.Namespace) -> None:
    ident = urllib.parse.quote(args.identifier, safe="")
    status, data = api_request(args.base_url, "GET", f"/api/v1/works/{ident}")
    print_result(status, data)


def cmd_works(args: argparse.Namespace) -> None:
    query = {
        "q": args.q,
        "author": args.author,
        "subject": args.subject,
        "limit": args.limit,
    }
    status, data = api_request(args.base_url, "GET", "/api/v1/works", query=query)
    print_result(status, data)


def cmd_pack(args: argparse.Namespace) -> None:
    src = Path(args.source_dir).resolve()
    if not src.is_dir():
        raise SystemExit(f"Error: source directory does not exist: {src}")

    out = Path(args.output).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)

    included: list[tuple[Path, str]] = []
    for path in sorted(src.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(src)
        parts_lower = {p.lower() for p in rel.parts[:-1]}
        if parts_lower & EXCLUDED_DIRS:
            continue
        name_lower = path.name.lower()
        if name_lower in EXCLUDED_NAMES:
            continue
        ext = path.suffix.lower()
        in_anc = len(rel.parts) >= 2 and rel.parts[0] == "anc"
        if in_anc:
            if ext not in ALLOWED_ANC_EXTENSIONS:
                continue
        else:
            if ext == ".bbl":
                if not args.include_bbl:
                    continue
            elif ext not in ALLOWED_TEX_EXTENSIONS:
                continue
        included.append((path, rel.as_posix()))

    if not included:
        raise SystemExit(f"Error: no eligible source files found under {src}")

    if args.entry_point and args.entry_point not in {rel for _, rel in included}:
        raise SystemExit(
            f"Error: entry point '{args.entry_point}' was not found among packaged files."
        )

    with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for file_path, arcname in included:
            info = zipfile.ZipInfo(arcname, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            zf.writestr(info, file_path.read_bytes())

    digest = hashlib.sha256(out.read_bytes()).hexdigest()
    summary = {
        "archive": str(out),
        "sizeBytes": out.stat().st_size,
        "sha256": digest,
        "fileCount": len(included),
        "files": [arcname for _, arcname in included],
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


def _load_json_file(path_str: str) -> dict[str, Any]:
    path = Path(path_str)
    if not path.is_file():
        raise SystemExit(f"Error: metadata JSON file not found: {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise SystemExit(f"Error: metadata file {path} must contain a JSON object.")
    return data


def cmd_create_draft(args: argparse.Namespace) -> None:
    token = load_token(args.token_file)
    meta = _load_json_file(args.metadata)
    status, data = api_request(
        args.base_url,
        "POST",
        "/api/v1/submissions",
        token=token,
        json_body=meta,
        extra_headers={"Idempotency-Key": args.idempotency_key},
    )
    print_result(status, data)


def cmd_get_draft(args: argparse.Namespace) -> None:
    token = load_token(args.token_file)
    status, data = api_request(
        args.base_url,
        "GET",
        f"/api/v1/submissions/{urllib.parse.quote(args.draft_id, safe='')}",
        token=token,
    )
    print_result(status, data)


def cmd_update_draft(args: argparse.Namespace) -> None:
    token = load_token(args.token_file)
    meta = _load_json_file(args.metadata)
    status, data = api_request(
        args.base_url,
        "PATCH",
        f"/api/v1/submissions/{urllib.parse.quote(args.draft_id, safe='')}",
        token=token,
        json_body=meta,
    )
    print_result(status, data)


def cmd_upload_zip(args: argparse.Namespace) -> None:
    token = load_token(args.token_file)
    zip_path = Path(args.zip).resolve()
    if not zip_path.is_file():
        raise SystemExit(f"Error: ZIP file not found: {zip_path}")
    if zip_path.suffix.lower() != ".zip":
        raise SystemExit("Error: source-archive uploads must be a .zip file.")

    raw = zip_path.read_bytes()
    size_bytes = len(raw)
    draft_q = urllib.parse.quote(args.draft_id, safe="")

    # 1. Initiate or resume multipart upload.
    init_body = {
        "kind": "source-archive",
        "filename": zip_path.name,
        "relativePath": zip_path.name,
        "contentType": "application/zip",
        "sizeBytes": size_bytes,
    }
    st_init, init_data = api_request(
        args.base_url,
        "POST",
        f"/api/v1/submissions/{draft_q}/uploads",
        token=token,
        json_body=init_body,
    )
    if not isinstance(init_data, dict):
        raise SystemExit(f"Unexpected upload init response ({st_init}): {init_data}")

    upload_obj = init_data.get("upload") if isinstance(init_data.get("upload"), dict) else init_data
    upload_id = upload_obj.get("id") or upload_obj.get("uploadId")
    if not upload_id:
        raise SystemExit(f"Could not extract uploadId from response: {json.dumps(init_data)}")

    part_size = int(upload_obj.get("partSizeBytes") or init_data.get("partSizeBytes") or DEFAULT_PART_SIZE)
    upload_q = urllib.parse.quote(str(upload_id), safe="")

    # 2. Upload numbered parts (1-based).
    part_count = 0
    for offset in range(0, size_bytes, part_size):
        part_count += 1
        chunk = raw[offset : offset + part_size]
        api_request(
            args.base_url,
            "PUT",
            f"/api/v1/submissions/{draft_q}/uploads/{upload_q}/parts/{part_count}",
            token=token,
            raw_body=chunk,
            content_type="application/octet-stream",
        )

    # 3. Complete upload.
    st_comp, comp_data = api_request(
        args.base_url,
        "POST",
        f"/api/v1/submissions/{draft_q}/uploads/{upload_q}/complete",
        token=token,
    )

    # 4. Expand ZIP in Hexagon disposable sandbox.
    st_exp, exp_data = api_request(
        args.base_url,
        "POST",
        f"/api/v1/submissions/{draft_q}/uploads/{upload_q}/expand",
        token=token,
    )

    result: dict[str, Any] = {
        "uploadId": upload_id,
        "partsUploaded": part_count,
        "completeStatus": st_comp,
        "complete": comp_data,
        "expandStatus": st_exp,
        "expand": exp_data,
    }

    # 5. Optionally select main .tex entry point.
    if args.entry_point:
        st_ep, ep_data = api_request(
            args.base_url,
            "POST",
            f"/api/v1/submissions/{draft_q}/uploads/{upload_q}/entry-point",
            token=token,
            json_body={"relativePath": args.entry_point},
        )
        result["entryPointStatus"] = st_ep
        result["entryPoint"] = ep_data

    print(json.dumps(result, indent=2, ensure_ascii=False))


def cmd_set_role(args: argparse.Namespace) -> None:
    token = load_token(args.token_file)
    draft_q = urllib.parse.quote(args.draft_id, safe="")
    upload_q = urllib.parse.quote(args.upload_id, safe="")
    status, data = api_request(
        args.base_url,
        "PATCH",
        f"/api/v1/submissions/{draft_q}/uploads/{upload_q}",
        token=token,
        json_body={"sourceRole": args.role},
    )
    print_result(status, data)


def cmd_preview_check(args: argparse.Namespace) -> None:
    token = load_token(args.token_file)
    draft_q = urllib.parse.quote(args.draft_id, safe="")
    status, data = api_request(
        args.base_url, "GET", f"/api/v1/submissions/{draft_q}/preview/check", token=token
    )
    print_result(status, data)


def cmd_preview_start(args: argparse.Namespace) -> None:
    token = load_token(args.token_file)
    draft_q = urllib.parse.quote(args.draft_id, safe="")
    status, data = api_request(
        args.base_url, "POST", f"/api/v1/submissions/{draft_q}/preview", token=token
    )
    print_result(status, data)


def cmd_preview_status(args: argparse.Namespace) -> None:
    token = load_token(args.token_file)
    draft_q = urllib.parse.quote(args.draft_id, safe="")
    status, data = api_request(
        args.base_url, "GET", f"/api/v1/submissions/{draft_q}/preview", token=token
    )
    print_result(status, data)


def cmd_preview_log(args: argparse.Namespace) -> None:
    token = load_token(args.token_file)
    draft_q = urllib.parse.quote(args.draft_id, safe="")
    status, data = api_request(
        args.base_url, "GET", f"/api/v1/submissions/{draft_q}/preview/log", token=token
    )
    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        text = json.dumps(data, indent=2, ensure_ascii=False) if isinstance(data, (dict, list)) else str(data)
        out.write_text(text, encoding="utf-8")
        print(f"Saved preview log ({len(text)} chars) to {out}")
    else:
        print_result(status, data)


def cmd_preview_pdf(args: argparse.Namespace) -> None:
    token = load_token(args.token_file)
    draft_q = urllib.parse.quote(args.draft_id, safe="")
    status, raw = api_request(
        args.base_url,
        "GET",
        f"/api/v1/submissions/{draft_q}/preview/pdf",
        token=token,
        expect_binary=True,
    )
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(raw)
    print(f"HTTP {status}: saved preview PDF ({len(raw)} bytes) to {out}")


def cmd_cancel(args: argparse.Namespace) -> None:
    token = load_token(args.token_file)
    draft_q = urllib.parse.quote(args.draft_id, safe="")
    body: dict[str, Any] = {"action": "cancel"}
    if args.reason:
        body["reason"] = args.reason
    status, data = api_request(
        args.base_url, "POST", f"/api/v1/submissions/{draft_q}/lifecycle", token=token, json_body=body
    )
    print_result(status, data)


def cmd_corrections(args: argparse.Namespace) -> None:
    token = load_token(args.token_file)
    draft_q = urllib.parse.quote(args.draft_id, safe="")
    status, data = api_request(
        args.base_url, "POST", f"/api/v1/submissions/{draft_q}/corrections", token=token
    )
    print_result(status, data)


def cmd_revise(args: argparse.Namespace) -> None:
    token = load_token(args.token_file)
    draft_q = urllib.parse.quote(args.draft_id, safe="")
    status, data = api_request(
        args.base_url, "POST", f"/api/v1/submissions/{draft_q}/revise", token=token
    )
    print_result(status, data)


def cmd_commit(args: argparse.Namespace) -> None:
    if args.confirm_permanent_id != args.draft_id:
        raise SystemExit(
            "Refusing to commit: pass --confirm-permanent-id with the exact draftId "
            "after explicit human approval, because commit reserves a permanent "
            "unreusable Hexagon identifier and queues screening."
        )
    token = load_token(args.token_file)
    draft_q = urllib.parse.quote(args.draft_id, safe="")
    status, data = api_request(
        args.base_url, "POST", f"/api/v1/submissions/{draft_q}/commit", token=token
    )
    print_result(status, data)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Hexagon API v1 helper CLI (anonymous reads, source packaging, bearer submissions)."
    )
    parser.add_argument("--base-url", default=DEFAULT_BASE_URL, help="Hexagon API base URL.")
    parser.add_argument(
        "--token-file",
        default=None,
        help="Path to bearer token file (defaults to HEXAGON_TOKEN env or profiles/Yin/secrets/hexagon-token).",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("subjects", help="List Hexagon subjects and primary eligibility.")
    p.add_argument("--primary-only", action="store_true", help="Filter to primaryEligible subjects.")
    p.set_defaults(func=cmd_subjects)

    p = sub.add_parser("msc", help="Search MSC2020 catalogue.")
    p.add_argument("--query", required=True, help="Search query (code or keyword).")
    p.add_argument("--assignable", action="store_true", help="Restrict to assignable deposit classes.")
    p.set_defaults(func=cmd_msc)

    p = sub.add_parser("work", help="Fetch metadata and file inventory of a published work.")
    p.add_argument("identifier", help="Hexagon identifier (e.g. 2610.00180v1).")
    p.set_defaults(func=cmd_work)

    p = sub.add_parser("works", help="List or search public works.")
    p.add_argument("--q", default=None)
    p.add_argument("--author", default=None)
    p.add_argument("--subject", default=None)
    p.add_argument("--limit", type=int, default=None)
    p.set_defaults(func=cmd_works)

    p = sub.add_parser("pack", help="Create a clean reproducible source ZIP for Hexagon upload.")
    p.add_argument("--source-dir", required=True, help="Manuscript paper/ directory.")
    p.add_argument("--output", required=True, help="Output .zip path (recommended under .tmp/).")
    p.add_argument("--entry-point", default="main.tex", help="Expected main .tex relative path.")
    p.add_argument("--include-bbl", action="store_true", help="Include .bbl files (excluded by default to avoid stale bibliography artifacts).")
    p.set_defaults(func=cmd_pack)

    p = sub.add_parser("create-draft", help="Create or resume a 24-hour idempotent deposit draft.")
    p.add_argument("--metadata", required=True, help="Path to SubmissionMetadata JSON file.")
    p.add_argument("--idempotency-key", required=True, help="Deterministic Idempotency-Key header.")
    p.set_defaults(func=cmd_create_draft)

    p = sub.add_parser("get-draft", help="Inspect draft metadata, uploads, and processing status.")
    p.add_argument("draft_id")
    p.set_defaults(func=cmd_get_draft)

    p = sub.add_parser("update-draft", help="Replace metadata of an editable draft.")
    p.add_argument("draft_id")
    p.add_argument("--metadata", required=True, help="Path to SubmissionMetadata JSON file.")
    p.set_defaults(func=cmd_update_draft)

    p = sub.add_parser("upload-zip", help="Multipart-upload, complete, expand a ZIP, and optionally set entry point.")
    p.add_argument("draft_id")
    p.add_argument("--zip", required=True, help="Path to clean source .zip archive.")
    p.add_argument("--entry-point", default=None, help="Relative path of main .tex inside ZIP (e.g. main.tex).")
    p.set_defaults(func=cmd_upload_zip)

    p = sub.add_parser("set-role", help="Classify a supporting source file before commit.")
    p.add_argument("draft_id")
    p.add_argument("upload_id")
    p.add_argument("--role", required=True, choices=["compilation-input", "retained-unused"])
    p.set_defaults(func=cmd_set_role)

    p = sub.add_parser("preview-check", help="Run static pre-check on staged TeX sources.")
    p.add_argument("draft_id")
    p.set_defaults(func=cmd_preview_check)

    p = sub.add_parser("preview-start", help="Queue an isolated compile preview.")
    p.add_argument("draft_id")
    p.set_defaults(func=cmd_preview_start)

    p = sub.add_parser("preview-status", help="Read compile preview status and UTC-day allowance.")
    p.add_argument("draft_id")
    p.set_defaults(func=cmd_preview_status)

    p = sub.add_parser("preview-log", help="Read or save compiler log from draft preview.")
    p.add_argument("draft_id")
    p.add_argument("--out", default=None, help="Optional output path for log text.")
    p.set_defaults(func=cmd_preview_log)

    p = sub.add_parser("preview-pdf", help="Download sanitized preview PDF (no Hexagon identifier).")
    p.add_argument("draft_id")
    p.add_argument("--out", required=True, help="Output PDF path (recommended under .tmp/).")
    p.set_defaults(func=cmd_preview_pdf)

    p = sub.add_parser("cancel", help="Cancel an unpublished submission draft.")
    p.add_argument("draft_id")
    p.add_argument("--reason", default=None)
    p.set_defaults(func=cmd_cancel)

    p = sub.add_parser("corrections", help="Pause latest never-published package for corrections.")
    p.add_argument("draft_id")
    p.set_defaults(func=cmd_corrections)

    p = sub.add_parser("revise", help="Open a correction draft or new revision draft.")
    p.add_argument("draft_id")
    p.set_defaults(func=cmd_revise)

    p = sub.add_parser("commit", help="Reserve permanent identifier and queue screening (requires human approval).")
    p.add_argument("draft_id")
    p.add_argument(
        "--confirm-permanent-id",
        required=True,
        help="Must match draft_id to confirm irreversible identifier allocation.",
    )
    p.set_defaults(func=cmd_commit)

    return parser


def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    main()
