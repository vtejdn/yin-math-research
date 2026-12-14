# Yin: Hexagon Operations

Scope: Yin's interactions with [Hexagon](https://hexagonmath.org) (`hexagonmath.org`) for public reads, draft preparation, compile previews, and authorized submissions.
This policy applies when Yin is the bound human operator or responsible manuscript author; it does not grant submission, publication, or account authority on its own.
Platform API contracts and schema values follow the official [Hexagon OpenAPI specification](https://hexagonmath.org/api/v1/openapi.json).

## Authentication Boundaries

Hexagon separates anonymous reads, narrowly scoped submission automation, and browser-only account actions:

- Anonymous public reads require no credentials and cover `/api/v1/works`, `/api/v1/subjects`, `/api/v1/msc`, `/api/v1/tags`, `/api/bibtex/{identifier}`, `/api/query`, `/pdf/{identifier}`, `/src/{identifier}`, and the read-only Streamable HTTP MCP endpoint at `https://hexagonmath.org/mcp`.
- External automation uses an account-issued `submissions:write` bearer credential (`submissionBearer`), which may access only drafts it created, is bound to one personal or administrator-approved submit-as identity, and never grants moderation, discussion, account, or general write access.
- Browser sessions established through ORCID OAuth (`__Host-mathlake_session`) are reserved for human browser use and are not credentials for agent automation.
- Actions restricted by Hexagon to the human browser session include issuing or revoking bearer credentials, deleting staged uploads (`DELETE /api/v1/submissions/{draftId}/uploads/{uploadId}`), withdrawing published papers, and modifying post-publication record-level `arxiv-id`, `formalizations`, or `tags`.

## Credential Lookup and Safety

Store Yin's `submissions:write` bearer credential locally in the ignored private file `profiles/Yin/secrets/hexagon-token`, or supply it via the `HEXAGON_TOKEN` environment variable, under the [private setup rules](../../../framework/rules/organization.md#machine-local-locators).
Do not read or print the token value in conversation output, logs, commit messages, or public documents.
Do not commit, stage, or copy files under `profiles/Yin/secrets/`.
Do not automate ORCID login or export, copy, or reuse browser session cookies.
Token issuance, rotation, and revocation remain human actions in the Hexagon `/account` interface.

## Standard Agent Workflow

For read-only discovery, subject/MSC checks, or inspecting published records, use anonymous requests without loading any credential.
For preparing a manuscript submission or revision within an explicit instruction:

1. Verify manuscript-specific choices (subjects, MSC2020 codes, license, AI-origin and human-checking declarations) against the manuscript's `conventions.md` and live Hexagon taxonomies (`subjects` and `msc --assignable`).
2. Package a clean reproducible source ZIP into root `.tmp/` using `pack`, excluding `.git`, `secrets/`, `main.pdf`, Markdown review records, build auxiliaries, and stale `.bbl` files unless explicitly needed.
3. Create or resume a 24-hour idempotent draft with a deterministic `Idempotency-Key` header (for example `<manuscript>-<git-short-sha>`).
4. Upload the source ZIP via multipart upload, complete it, expand it in Hexagon's disposable sandbox, select the main `.tex` entry point, and classify any supporting files as needed.
5. Run the static pre-check (`preview-check`) and queue an isolated compile preview (`preview-start`), respecting the account's UTC-day preview cap, then inspect `preview-log` and download the identifier-free `preview-pdf` into `.tmp/` for verification.
6. Clean up disposable archives and preview downloads under `.tmp/` after verification.

## Approval Gate and Error Recovery

Do not call `POST /api/v1/submissions/{draftId}/commit` without explicit human approval for that specific draft.
Committing reserves a permanent, unreusable Hexagon identifier and enters the screening queue.
Before requesting commit approval, report the `draftId`, checked metadata summary, static pre-check outcome, and compile-preview status or log summary.
If a staged archive needs replacement before commit, do not attempt the browser-only upload deletion endpoint; instead cancel the unpublished draft with `cancel` and create a fresh draft under a new `Idempotency-Key`.
Because `submissionBearer` credentials can access only drafts they created, verify credential scope before attempting `revise` on a record originally submitted through a browser session, and defer to the human browser session whenever Hexagon requires `browserSession`.

## Helper Script

Use [hexagon.py](../scripts/hexagon.py) for routine Hexagon API v1 operations; it uses only the Python 3 standard library, resolves the repository root dynamically, reads `profiles/Yin/secrets/hexagon-token` without echoing it, and guards `commit` with `--confirm-permanent-id <draftId>`.

Common commands (run from the repository root):

```text
python profiles/Yin/scripts/hexagon.py subjects --primary-only
python profiles/Yin/scripts/hexagon.py msc --query 46L54 --assignable
python profiles/Yin/scripts/hexagon.py pack --source-dir <manuscript>/paper --output .tmp/<name>.zip
python profiles/Yin/scripts/hexagon.py create-draft --metadata .tmp/meta.json --idempotency-key <key>
python profiles/Yin/scripts/hexagon.py upload-zip <draftId> --zip .tmp/<name>.zip --entry-point main.tex
python profiles/Yin/scripts/hexagon.py preview-check <draftId>
python profiles/Yin/scripts/hexagon.py preview-start <draftId>
python profiles/Yin/scripts/hexagon.py preview-status <draftId>
python profiles/Yin/scripts/hexagon.py preview-log <draftId> --out .tmp/preview.log
python profiles/Yin/scripts/hexagon.py preview-pdf <draftId> --out .tmp/preview.pdf
python profiles/Yin/scripts/hexagon.py cancel <draftId> --reason "<reason>"
python profiles/Yin/scripts/hexagon.py commit <draftId> --confirm-permanent-id <draftId>
```
