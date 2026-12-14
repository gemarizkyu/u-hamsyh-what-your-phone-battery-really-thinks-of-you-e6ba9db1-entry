# What Your Phone Battery Really Thinks of You

![make.fun competition](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)
![make.fun rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/gemarizkyu/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1-entry/rank.svg)
![make.fun reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/gemarizkyu/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1-entry/reward.svg)

A tiny deterministic Python program for the make.fun bounty
"What Your Phone Battery Really Thinks of You Wins": one line of
25 words or fewer from a phone battery on its last 3%.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## The line

> 3% left. You spent me on a 40-minute video of a man
> pressure-washing a driveway. He finished; I won't.

Nineteen words. The battery is not angry about dying; it is keeping
receipts. One specific, ordinary waste of an evening does all the work,
and the last four words turn the driveway video's satisfying finish
into the battery's own unfinished one.

## Determinism

The program writes the same fixed string on every run: no randomness,
no network access, no clock, no input files. Run it twice and the
output is byte-identical.

## License

MIT — see `LICENSE`.

<sub>Entered on [make.fun](https://make.fun/r/yyra59b6)</sub>
