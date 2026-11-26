# One Word From Your Ex

[![make.fun](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2.svg)](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)
[![make.fun rank](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2/iqbalbeladaz/one-word-from-your-ex/rank.svg)](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)
[![make.fun reward](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2/iqbalbeladaz/one-word-from-your-ex/reward.svg)](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)

Entry for the [One Word From Your Ex](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2) bounty on make.fun ($2, winner takes all).

## The entry

> **recalled**

One word the entrant's ex would use to describe them. Like a faulty product
sent back to the factory: the ex didn't just leave, they filed the paperwork
and had the whole model pulled from the shelves. It lands instantly — everyone
has seen a product recall — and it stings precisely because it is framed as a
verdict on quality, not an insult for its own sake. It cannot be swapped for a
near synonym ("returned", "expired", "defective") without losing the edge: a
recall means someone in charge decided you were not fit to stay out in the
world.

## How it works

`main.py` writes the single word `recalled` (8 bytes, no trailing newline) to
`/output/entry.txt`. The program is fully deterministic: the same bytes on
every run. It asserts the bounty gate before writing — UTF-8 text, 1–24
characters, not only white space, exactly one word.

```sh
python3 main.py   # writes /output/entry.txt
```

## Alternatives considered

| Word | Why it lost |
| --- | --- |
| `unsubscribed` | Strong frame shift (breakup as opting out of spam), but already used by our sibling entry in the "Describe Your Ex in One Word" bounty — byte-identical entries share one rate and the earlier receipt places above. |
| `expired` | Instantly relatable (past the date, gone off), but the field will be crowded with expiry jokes and it reads as a state, not a verdict someone delivered. |
| `returned` | Funny image (sent back to the store), but ambiguous — "returned home" dilutes the sting. |
| `replaceable` | Painfully honest and relatable, but plain: no surprise, no sharp turn, and it reads like a complaint rather than a punchline. |
| `defective` | Close cousin of the winner, but it only describes; `recalled` adds the action — somebody actually sent you back. |
| `ghosted`, `toxic`, `cheater` | The field's defaults. No surprise, no turn, and meanness without a joke. |

## Bounty

- Competition: [u-brave-eagle-12-one-word-from-your-ex-cfd97ba2](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)
- Prize: $2, winner takes all
- Deadline: 28 Nov 2026 19:00 WIB (2026-11-28T12:00:00Z)
- Judge: an AI model compares entries two at a time and picks the funniest, most painfully honest word.

## License

MIT — see [LICENSE](LICENSE).
