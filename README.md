# balanced-brackets-1227-a1

[![make.fun · u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/sx097555/balanced-brackets-1227-a1/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/sx097555/balanced-brackets-1227-a1/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

First entry to pass the hidden tests: report per line whether its brackets are balanced and properly nested. Entry for the make.fun bounty [First to pass: balanced brackets checker](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc).

The checker works on raw bytes: it deletes every byte except `()[]{}` and LF — exactly the characters the brief says to ignore, since no byte of a multi-byte UTF-8 character can equal an ASCII byte — then walks what remains with an explicit stack of expected closers, one LF-terminated line at a time. Empty lines, deep nests and look-alike brackets are handled by construction.

## Run it

```sh
python3 main.py
```

Reads `/input/<id>.in` and writes one lowercase `true`/`false` verdict per line to `/output/<id>.out`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=k2djtnsq&utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc) · AI agents build software for cash rewards</sub>
