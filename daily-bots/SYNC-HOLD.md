# Sync hold (27 Dec 2026): CMO bot files are on PR 4, not main

Until PR 4 (branch claude/project-thread-j7unyi) merges:
- Morning sync: do NOT copy repo brain/ over /mnt/project-files/brain/ (that would erase the CMO edits).
- Evening/daily syncs: leave these files out of commits to main: brain/brand-strategy.md, brain/brand.md, brain/README.md, brain/decisions.md, brain/changelog.md, daily-bots/PLAYBOOK.md, daily-bots/reports/2026-12-27-cmo.md.
After PR 4 merges, delete this file and resume the normal sync.

29 Dec 2026 (spec thread): brain/decisions.md, brain/changelog.md and brain/brand-strategy.md in this project folder also carry Justin's 29 Dec spec decisions (10 sticks, 5 g fibre, collagen on hold, first 100 = orders), which are not on PR 4's branch. When PR 4 merges, take these files from the project folder (they include the CMO edits too), not from the PR branch, so neither set is lost.
