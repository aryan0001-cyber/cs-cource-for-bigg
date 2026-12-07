# Terminal track: Git and Linux

This track runs in a terminal (PowerShell or Git Bash on Windows, or any Linux or Mac terminal). A notebook can't check it, so each task ends with a "You should see" line. If you see something different, you've found the thing to fix.

Do about 15 to 20 minutes a day. Keep the same test folder throughout, so each day builds on the last.

## Setup (once)
1. Install Git from git-scm.com.
2. Create a folder: `mkdir cs-practice` then `cd cs-practice`.
3. Run `git init`. You should see: `Initialized empty Git repository`.

## Week 2 (this week's skills track)

**Day 1: find your way around.** Commands: `pwd`, `ls`, `cd ..`, `mkdir notes`.
- You should see: the folder path from `pwd`, and `notes` in `ls` after you create it.

**Day 2: save your first version.** Create `notes/hello.txt` with one line, then:
```
git add notes/hello.txt
git commit -m "add hello note"
git log --oneline
```
- You should see: your commit message in the log.

**Day 3: search and filter.** Commands: `grep -r "TODO" .`, `ls -l`, `find . -name "*.txt"`.
- You should see: the matching lines or file names.

**Day 4: branches.** Run `git switch -c experiment`, change a file, commit, then `git switch main`.
- You should see: the change is gone on `main`, and back again when you switch to `experiment`.

**Day 5: undo safely.** Edit a file, then `git restore <file>`.
- You should see: the file goes back to its last committed version.

**Day 6: pipes.** Run `cat notes/hello.txt | wc -l`.
- You should see: the number of lines in the file. A pipe sends one command's output into the next.

**Day 7: review.** Run `git log --oneline` and `git status`. Write one sentence on what each command does.

## Why this matters for software work
Every team uses Git, and most servers are run from a Linux terminal. You'll use these commands on every project you touch.
