# adwit-agent

**The open-source brain of [Adwit](https://adwit.eu): it looks at mobile ads and tells parents which ones aren't for kids.**

> Status: early scaffold. The taxonomy is a first draft; the classifier is not implemented yet.

Free games show children ads for gambling, dating, sexualized content and scams. Parental controls don't filter ads inside general-audience apps. Adwit observes the ads those apps actually show, classifies them, scores each app and explains the result to parents in plain words.

This repository contains the parts that judge ads. They are public so anyone can check **why** an app gets a given score.

| Module | What it does | Status |
|---|---|---|
| [`taxonomy.yaml`](adwit_agent/taxonomy.yaml) | Ad categories, examples and severity | Draft v0.1 |
| `taxonomy.py` | Loads and validates the taxonomy | Done |
| `classifier.py` | Classifies an ad creative (image + metadata) into a category | Not started |
| `scoring.py` | Turns observed ads into a risk score per app | Draft |
| `report.py` | Writes the parent-facing summary | Not started |

## What this repo is not

- **Not a spy tool.** It processes ad creatives only: no browsing history, messages or location.
- **Not the ad collector.** The tooling that captures ads from apps is not part of this repository.
- **No ad images.** Creatives belong to their advertisers and some are explicit. Evaluation results are published as annotations and metrics, not images.

## Quick start

Requires Python 3.10+.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

API keys (for the vision model, once the classifier exists) go in a local `.env` file, never in the code. See [`.env.example`](.env.example).

## Categories (v0.1)

| Id | Category | Default severity |
|---|---|---|
| `gambling` | Gambling, casino, betting, loot-box style money games | high |
| `sexualized` | Sexual or suggestive content | high |
| `dating` | Dating and hookup apps | high |
| `scam` | Fake prizes, fake virus warnings, phishing, impossible offers | high |
| `violence` | Graphic violence, gore, horror | medium |
| `manipulative_purchase` | Pressure to buy: fake timers, "only 1 left", pay-to-win aimed at kids | medium |
| `disguised_ad` | Ad that looks like part of the game or a system message | medium |
| `ok` | Nothing inappropriate for a child | none |

Full definitions and examples: [`adwit_agent/taxonomy.yaml`](adwit_agent/taxonomy.yaml).

## Contributing

Feedback on the taxonomy is the most useful contribution right now: missing categories, unclear boundaries, examples. Please open an issue.

## License

[GNU AGPL-3.0](LICENSE). You can use, modify and share this code. If you run a modified version as a service, you must publish your changes under the same license.

Copyright © 2026 Chaouki Messaoudi.
