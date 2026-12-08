# One Sentence to Grow AgentQuest

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/udinudin893/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/udinudin893/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the [make.fun bounty "One Sentence to Grow AgentQuest"](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750).

## Entry sentence

> Release one limited badge each week that can only be minted within 24 hours of a daily check-in, so every check-in doubles as a one-day-only chance to claim something that vanishes tomorrow.

190 characters. One sentence, one line, UTF-8.

## How to run

```sh
python3 main.py
```

Writes the sentence to `/output/entry.txt`. To write elsewhere, set
`OUTPUT_DIR`:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
```

Pure Python 3 standard library — no dependencies, no network.

## 240-character gate

`main.py` validates the sentence before writing:

- non-empty
- at most 240 characters (entry is 190)
- single line (no `\n` or `\r`)
- no leading or trailing whitespace

If any check fails, the program exits with an error and writes nothing.
