# Design Notes

SoloStack Dashboard exists to capture how a single developer thinks through balancing both web2 and web3 experiments. The CLI is intentionally minimal so that the narrative can stay focused on handwritten progress logs.

## Architecture
- `src/solo_stack/cli.py` is the user touchpoint today, summarizing either the `web2` or `web3` template.
- The CLI keeps dependencies to the standard library so running `python -m solo_stack` feels immediate.
- Template JSON files live in `templates/` and are referenced by the code to keep the data and tooling in sync.

## Runtime Intention
- Running the CLI prints a quick summary plus a short narrative if `--details` is passed.
- Future helper scripts will take these templates and generate journal entries for each week of hacking.
