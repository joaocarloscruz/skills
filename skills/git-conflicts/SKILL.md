---
name: git-conflicts
description: Resolve a merge, rebase, cherry-pick or stash conflict without losing either side's work. Use when git reports conflicts, or when a rebase went wrong.
---

# Git conflicts

Markers show where text overlapped, not where meaning did. Find out what each side was trying to do, then write code that does both.

1. **Look before touching.** `git status` for the operation in progress and for unrelated work to protect. `git ls-files -u` for every conflict, including deletes and binaries, which have no markers.
2. **Know which side is which.**

   | | ours (stage 2) | theirs (stage 3) |
   |---|---|---|
   | merge | your branch | the branch coming in |
   | **rebase** | **the branch you're rebasing onto** | **your commit** |
   | cherry-pick | your branch | the picked commit |

   In a rebase, taking "ours" throws your own work away.
3. **Read both intents.** `git log --merge -p -- <file>` in a merge, `git rebase --show-current-patch` in a rebase. See the versions with `git show :1:<file>` (base), `:2:` and `:3:`. `git checkout --conflict=zdiff3 -- <file>` adds the base to the markers. It also resets that file, so run it before editing.
4. **Resolve by kind.**
   - **Both added different things:** keep both. Check the order and duplicate imports.
   - **Both changed one thing:** write what satisfies both. If they contradict, ask.
   - **One moved it, one edited it:** make the edit in the new place.
   - **One deleted it, one edited it:** find out why it was deleted. The edit may belong elsewhere.
   - **Lockfile or generated file:** resolve the source, then regenerate. Never merge it by hand.
   - **Two migrations with one number:** renumber the one that hasn't been deployed.
5. **Find the conflicts git didn't.** One side renamed a function and the other added a call to the old name. It merges clean and breaks. Search for removed names, then build and run both sides' tests.
6. **Finish.** `git add` only the files you resolved. `git diff --check` finds leftover markers. `git ls-files -u` prints nothing. Read `git diff --cached`, then run `--continue`. A rebase can stop again.

`--skip` drops the commit. Use it only when that change is already in the base.

`git rerere` remembers resolutions, for when the same conflict keeps coming back.

## When it went wrong

`--abort` returns to the start. After it's finished, `git reflog` still has the old tip. Check `git status` before `git reset --hard ORIG_HEAD`, because it destroys uncommitted work. After a rebase, `git range-diff ORIG_HEAD...HEAD` shows what changed in your commits.

Finishing a rebase isn't permission to force-push. When you have it, use `--force-with-lease`.
