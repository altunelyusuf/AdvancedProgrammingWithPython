# Handover Inbox

**Closed on 2026-12-23.** Handovers for SEN0414 now go to the inbox of the course's own repository. Deliver nothing here. The log below this folder stays as history.

This is where other sessions deliver handovers addressed to this repository (SEN0414 Advanced Programming, course materials).
A session delivers into `pending/`; this repository's own session reviews and moves each file.

`pending/` — items not yet reviewed.
`accepted/` — adopted.
`rejected/` — considered and declined.
`deferred/` — real, not dismissed, not yet acted on.

Cross-session handovers go to the recipient's own `07-handover-inbox/pending/` (OE Operating Discipline v2.42.0, L-115).
This repository's session checks `pending/` at every session start. Each decision adds one line to `HANDOVER_LOG.md`.
Replies to handovers this repository sent go into `pending/` as well, named
`RESPONSE_<sender>_to_<recipient>_<subject>_v1_0_0.md`. What this repository sends out stays in `09-handovers-out/`.
