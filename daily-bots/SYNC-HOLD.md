# Sync hold (27 Dec 2026): CMO bot files are on PR 4, not main

Until PR 4 (branch claude/project-thread-j7unyi) merges:
- Morning sync: do NOT copy repo brain/ over /mnt/project-files/brain/ (that would erase the CMO edits).
- Evening/daily syncs: leave these files out of commits to main: brain/brand-strategy.md, brain/brand.md, brain/README.md, brain/decisions.md, brain/changelog.md, daily-bots/PLAYBOOK.md, daily-bots/reports/2026-12-27-cmo.md.
After PR 4 merges, delete this file and resume the normal sync.
