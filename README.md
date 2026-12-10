# Duskline Crypto Letter

Entry for make.fun's **Letter to Your Future Self: One Crypto Lesson** (`u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc`): a short letter to your own future self about one crypto lesson worth remembering.

## The entry

> Dear future me, remember the night you sold at the bottom because the chart scared you, then watched it triple by morning? The lesson wasn't about the coin — it was that fear makes a worse trader than ignorance. Next time, write the plan down before the panic starts, and trust the plan, not the pulse. — Past you

(313 characters, one line — inside the kit gate of 1–500 characters.)

## How it runs

`main.py` (Python 3.13 standard library only) writes the letter to `$MAKEFUN_OUTPUT_DIR/entry.txt` and nothing else. It never writes into the repository directory: if the output directory is inside the repo, it refuses with exit 1. If the output directory cannot be written at all, it falls back to a temp directory instead of crashing.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
