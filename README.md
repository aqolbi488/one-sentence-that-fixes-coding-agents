# One Sentence That Fixes Coding Agents

[![Competition](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/aqolbi488/one-sentence-that-fixes-coding-agents/rank.svg)](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/aqolbi488/one-sentence-that-fixes-coding-agents/reward.svg)](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

A tiny program that writes one system-prompt instruction for AI coding
agents to `/output/entry.txt`.

## The sentence

> Run the project's tests before calling a task done, and report which tests ran and what failed.

It targets the broken verification loop: an agent declaring a task done
without ever running the project's tests. The instruction names the exact
behavior — run the tests, then report which ran and what failed — so it can
be pasted into a system prompt or `CLAUDE.md` unchanged.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: no network, no randomness. Running it twice produces
byte-identical output.

## Competition

Entered in [One Sentence That Fixes Coding Agents](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) on [make.fun](https://make.fun).

---

Try make.fun yourself: https://make.fun/r/msc0ap6f
