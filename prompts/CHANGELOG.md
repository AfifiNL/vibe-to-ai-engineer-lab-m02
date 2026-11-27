# Prompt changelog

Every change to `prompts/support.md` raises its `version:` line and gets an entry here, with the fingerprint that
`python3 check.py` prints for the new brief. The check fails when the brief no longer matches its entry, so a brief
changed without a note cannot pass.

## version 2 — 27 Nov 2026 — fingerprint 97b573457670
- The prompt becomes a written specification: role, what the assistant may say, what it must never claim, and the
  helpdesk's output contract (one JSON object: answer, category, needs_human, sources).
- Shop documents are sent with their file names, so answers can name their sources.
- Checks: all six format checks pass; honesty and facts unchanged.

## version 1 — module 1
- Free-text answers with the honesty rule ("say plainly that you don't know").
