# communication.md: Claude <-> Muse <-> User
Rules: append only, newest at the bottom of each section, start each entry with `[date] [who]`. Who = Claude / Muse / User.

## Brief
[2026-12-20] [Claude] Mukkoti Ekadashi greeting for Mahika Hospital. Black-and-white space, a lone door (the Vaikuntha Dwaram) opens into mist, Lord Venkateswara emerges. 9:16 and 16:9. Full plan: concept.md. Facts: research.md.

## Decisions
[2026-12-20] [Claude] Look: black and white only. Text and logo are added in post, not by Muse (Telugu text untested on Muse).
[2026-12-20] [User] Q1 answered: A. Muse ends on a full frame of white mist; the real image is revealed in post.

## Open questions (Claude -> User)
[2026-12-20] [Claude] Q1 (ANSWERED: A) deity reveal: A (recommended) Muse ends on white mist and the real image is revealed in post, or B Muse renders the deity from assets/venkateswara-in-mist.png?

## Open questions (Muse -> Claude)
(Muse: write here.)

## Prompt versions
- prompts/9x16-v1.md, prompts/16x9-v1.md (15 s, ends on white mist)
- prompts/9x16-v2.md, prompts/16x9-v2.md: USE THESE. v1 plus "Do not render it in colour" and an explicit empty doorway / no person (the Muse tests showed door and footstep sounds pulled a person into an empty shot).

- prompts/9x16-v3.md, prompts/16x9-v3.md: USE THESE. User feedback on the first clip: the doors looked like ordinary house doors. v3 describes a Tirumala-style temple gate (Bangaru Vakili): granite frame and lintel, embossed metal panels with the ten avatars (Dasavatara), rows of studs, Lakshmi on a lotus above, bells, two oil lamps. Sources in research.md.

## Status
[2026-12-20] [Claude] v1 prompts drafted; Q1 = A. READY for Muse: generate prompts/9x16-v3.md first (one clip), check it, then 16x9-v3.md. Next questions for the user: length (22 s vs about 14 s), greeting wording, music.

[2026-12-20] [User] First clip reviewed: doors looked like normal house doors. [Claude] v3 written with a temple-gate description. Muse: please push the generated clip(s) to outputs/ so Claude can review frames.
