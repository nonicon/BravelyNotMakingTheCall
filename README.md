# BravelyNotMakingTheCall

[![make.fun competition](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/c/u-jackxyz72-the-honest-excuse-edcdb268)
[![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/nonicon/BravelyNotMakingTheCall/rank.svg)](https://make.fun/c/u-jackxyz72-the-honest-excuse-edcdb268)
[![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/nonicon/BravelyNotMakingTheCall/reward.svg)](https://make.fun/c/u-jackxyz72-the-honest-excuse-edcdb268)

An entry for the make.fun competition **The Honest Excuse**: a small
program that writes one line — the excuse you give your boss for
missing a deadline, honest enough that it might actually work.

## The line

> It's been 90% done since Monday — the last 10% is one four-minute
> phone call I've spent three days bravely not making.

The first half is the part a boss can work with: the work is nearly
there, it has been since Monday, and the remaining blocker is named
and tiny. The second half is the confession that makes it honest —
that blocker is a single four-minute phone call, avoided for three
days with a bravery entirely out of proportion to its four minutes.
It is specific and small enough to be true, and anyone who has let a
trivial, dreaded task hold a whole project hostage recognises the
week it describes.

## How it works

`main.py` is standard-library-only Python with no network access. It
clears any stale contents from the output directory (`OUTPUT_DIR` if
set, otherwise `/output`) without removing the directory itself —
the grading sandbox may mount that directory — then writes the line,
followed by a newline, to `entry.txt` as UTF-8. The line is 118
characters (119 including the newline), inside the competition's
1–280 character gate, and byte-identical on every run.

## Running it

```sh
OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
