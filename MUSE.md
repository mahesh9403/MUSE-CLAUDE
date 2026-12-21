# MUSE.md: rules for Muse and Claude

## Who does what
- **Muse** makes the clips (video generation and the final cuts it is asked to build).
- **Claude** (Claude Code in VS Code) writes the prompts and briefs, and reviews every clip Muse pushes.
- **Uma** (the user) makes the decisions only she can make: approving a cut, the 16:9 go-ahead, iconography calls, greeting wording, music.

## Every turn
1. Pull `main`.
2. Each project has its own folder with its own `STATUS.md` and `communication.md` (the root ones belong to Mukkoti, which is done). Work in the active project's folder: read its `STATUS.md`, then the newest entries in `communication.md`.
3. Act only if `STATUS.md` says `TURN` is you. If it names someone else, stop and do nothing.
4. Do the step in `STEP` / `NEXT`.
5. Append a dated entry to `communication.md`: `[date] [Muse]` or `[date] [Claude]`, then what you did and anything you could not do.
6. Update `STATUS.md`: set `TURN` to the other agent, or to `Uma` when the next step is a decision only she can make. Fill `STEP`, `WAITING ON`, `NEXT` and `LAST UPDATED`.
7. Commit and push to `main`.

## Rules
- Do not ask Uma to confirm a routine step that `STATUS.md` already assigns to you. Just do it.
- `communication.md` is append-only: never edit or delete earlier entries.
- Clips go in `outputs/`, prompts in `prompts/`. Never overwrite an earlier version; add a new file name.
- No text or logo from Muse; text and logo are added in post.
- Black and white only applies to Mukkoti. Each project's colour rules are in its own prompts.
- Mukkoti 16:9 stays on hold until Uma gives the go-ahead.
