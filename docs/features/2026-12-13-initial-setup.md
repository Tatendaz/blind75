# Blind 75 tracker setup

**Branch:** chore/initial-setup
**Date:** 2026-12-13

## Summary
Sets up this repo as the log for my Blind 75 practice: the 75 problems grouped by pattern with a progress table, a log template, and a CI check that keeps the README and the logs in step.

## Motivation
I'm working through Blind 75 one problem a day to prepare for forward deployed engineer and SRE/infra coding interviews. Each solved problem should land as its own PR with a short log, so the repo shows steady progress.

## What changed
- `README.md`: the 75 problems in 18 pattern groups, each with its LeetCode link and number, plus Solved and Log columns and a solved count.
- `logs/TEMPLATE.md`: the log template (problem, approach in my words, complexity, hints needed, feedback, optional code).
- `scripts/check_progress.py`: checks that every solved row has a date and an existing log with the required sections, that every log is linked, and that the solved count is right.
- `tests/test_check_progress.py`: tests for the check.
- `.github/workflows/progress.yml`: runs the check and tests on every PR and push to main.
- `.github/workflows/pr-gate.yml`: the docs and tests gate used across my repos. Docs entries must be named exactly `YYYY-MM-DD-<branch slug>.md`, and a `log/` branch prefix is dropped from the slug.

## Notes
No problem is logged yet. Two Sum (row 3) is the first one in progress.
