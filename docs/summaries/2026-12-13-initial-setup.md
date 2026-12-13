# Blind 75 tracker setup

**Branch:** chore/initial-setup
**Date:** 2026-12-13

## Prompts
1. "Create a blind75 repo for me and make it public and use that with PRs and merge logs of each problem I solve"

## Steps taken
- Built the README from the Blind 75 list grouped by pattern (Arrays & Hashing through Bit Manipulation), numbered 1 to 75 in study order.
- Added the log template, the progress check script and its tests (15 passing locally).
- Added CI: a progress workflow and the shared PR gate.

- Addressed CodeRabbit's review: exact docs-file matching, slug passed through env, read-only workflow permissions, headings checked outside code fences, test fixtures independent of live progress.

## Decisions
- Logs are named `logs/NNN-slug.md`, where NNN is the row number in the README, so they sort in study order.
- Code in a log is optional, because most problems are talked through on a phone first.
- The check script uses only the Python standard library, so CI needs nothing but pytest.
