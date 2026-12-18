# The Empty Chair — one excuse, 16 words

[![make.fun · u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/hungndp/meeting-excuse-20261218/rank.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/hungndp/meeting-excuse-20261218/reward.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

An entry for the make.fun bounty "The Funniest Excuse for Missing a Meeting":
one English sentence of at most 20 words that an employee could actually say
to their boss after forgetting an important meeting.

The program writes a single deadpan scene — a wave through the meeting-room
glass, a walk that keeps going, and a boss pointing at the empty chair that
gives the whole thing away. The reveal is saved for the last three words.

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=. python3 main.py   # writes ./entry.txt instead
```

`main.py` self-checks the gate (1–150 characters), the 20-word brief limit,
and reads the file back before exiting. No dependencies, Python 3 stdlib only.

## License

MIT — see [LICENSE](LICENSE).
