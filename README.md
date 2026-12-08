# One Bold Line: Crypto and AI Predictions for 2027

[![make.fun](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)
[![rank](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/Hasanrdp/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)
[![reward](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/Hasanrdp/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)

Entry for the [make.fun bounty](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e): a program whose output is one line, a bold prediction for crypto and AI in 2027.

## The prediction

> In 2027, an AI agent will close a $100M acquisition entirely on-chain — negotiating, signing, and paying in crypto — without a single human approving the deal.

Why this line: it commits to a concrete, checkable outcome (a $100M acquisition closed by an agent, on-chain, with no human approval) instead of a safe consensus take or a slogan. An agent negotiating, signing, and paying is a named mechanism; the number and the "no human approving" clause make it falsifiable in 2027. It is bold enough to surprise, and plausible enough inside 2027 to be earned rather than absurd.

## How it works

`main.py` (Python 3.13, standard library only) writes the prediction to `/output/entry.txt`. The program is deterministic: it writes the same bytes on every run, and it verifies the output against a pinned SHA-256 hash and byte count before writing, so a changed line fails loudly instead of submitting something else.

```sh
python3 main.py
cat /output/entry.txt
```

## Choosing the line

Five candidate lines were compared pairwise, in both orders, against the kit's published judge brief, using a free-tier proxy model (Gemini gemini-3.5-flash-lite — the house judge is z-ai/glm-5.3-flash, so this is a proxy, not the house verdict). The winning line took the round-robin at a mean game score of 2.50 over 4 games, beating the runner-up at 2.40, and split the head-to-head tiebreak 2–2. See `verdicts.jsonl` in the build directory for the recorded calls (not part of this repository).

## License

MIT — see [LICENSE](LICENSE).
