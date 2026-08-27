---
name: unlock-pdf-encryption
description: >-
  Remove PDF owner/restriction encryption and digital-signature locks that block
  uploads even when no open password is required. Use when a portal rejects a PDF
  with "encrypted not allowed", "encryption not allowed", signed PDF upload
  failures, or the user asks to unlock/decrypt a PDF for visa, AFP, university,
  or similar document uploads.
---

# Unlock PDF encryption (upload-safe copies)

## Problem

Many official PDFs (transcripts, AFP, completion letters) open **without a password** but still have:

- `/Encrypt` with an empty user password (owner restrictions)
- Digital signatures / DocMDP locks

Upload portals often reject these as "encrypted" even though the user can open them.

## Rules

1. **Never overwrite the original.** Write to `<parent>/unlocked/<same-filename>.pdf`.
2. Prefer **pikepdf** (reliable AES + empty-password decrypt). Do not start with pypdf clone (often fails on these files).
3. Confirm encryption first, then unlock, then verify `/Encrypt` is gone.
4. Tell the user the exact unlocked path to upload.
5. Do **not** rasterize/flatten to images unless pikepdf fails and the user explicitly agrees (visual rewrite; last resort).

## Workflow

### 1. Inspect

```python
import pikepdf
from pathlib import Path

src = Path(r"PATH.pdf")
with pikepdf.open(src, password="") as pdf:
    print(pdf.is_encrypted, len(pdf.pages))
```

If open fails without `password=""`, try empty string; if a real password is required, ask the user.

### 2. Unlock (preferred: script)

```bash
python ~/.cursor/skills/unlock-pdf-encryption/scripts/unlock_pdf.py "PATH.pdf"
```

Multiple files:

```bash
python ~/.cursor/skills/unlock-pdf-encryption/scripts/unlock_pdf.py "a.pdf" "b.pdf"
```

On Windows, expand `~` to the user profile if the shell does not:

```bash
python "$env:USERPROFILE\.cursor\skills\unlock-pdf-encryption\scripts\unlock_pdf.py" "PATH.pdf"
```

### 3. Verify

Re-open the output with pikepdf; `is_encrypted` must be `False` and raw bytes must not contain an `/Encrypt` dictionary.

### 4. Report

One line: unlocked path. Mention originals are unchanged.

## Dependency

```bash
pip install pikepdf
```

## What the unlock does

- Opens with empty password when needed
- Saves with `encryption=False`
- Drops `/AcroForm` when present (signature widgets); page visuals usually remain

Signature **cryptographic** validity is broken on purpose — that is required for many upload filters. Keep the original for records.
