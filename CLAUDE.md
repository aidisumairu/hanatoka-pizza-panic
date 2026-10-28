# Pizza Panic on Hanatoka Engine

The game repo for Pizza Panic (Arcade Lab, v1.02): its supported version (data-file SHA-1s), differences,
enhancements and packaging; the engine and the Pizza Panic module are in hanatoka-engine (`E:\Code\hanatoka-engine`):
read its CHECKPOINT.md first, it holds the standing rules and the next steps.

- Never commit or distribute the game's files or anything generated from them; the player's installed copy is the only
  source.
- Commit and push after each task, no attribution lines.
- MIT; credit the user as "aidisumairu".
- Milestones: TASKS.md (keep it up to date). The engine is the `hanatoka` submodule: after engine commits, move it
  forward with `git -C hanatoka pull` (or `git submodule update --remote`) and commit the new pointer here.
