[![make.fun · u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![rank](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/AARenor/mf_u_namduong_dev1809_mom_just_le_2_0500/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/AARenor/mf_u_namduong_dev1809_mom_just_le_2_0500/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)

# Mom just learned to text

A tiny Python program that writes one short text for this make.fun bounty. The line is the sort of message a parent sends the moment texting clicks.

## Run

Python 3.13 is enough. The script uses only the standard library and does not open a network connection.

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Standard error prints how many characters were written. The output folder is created when it is missing.

`MAKEFUN_OUTPUT_DIR` chooses the folder. When that variable is unset, `OUTPUT_DIR` is used instead. When neither is set, the file goes in `/output`.

## `out/entry.txt`

With the output folder set to `out`, the program writes `out/entry.txt`. The file is UTF-8. It contains only the message bytes: no trailing newline, and no extra blank line after the text. Before writing, the program checks that the message length is between 1 and 280 characters.
