# The Honest Excuse

Entry for the make.fun bounty `u-jackxyz72-the-honest-excuse-edcdb268`
by sagaevil530 (repository `u-jackxyz72-the-honest-excuse-edcdb268-entry`).

## What it does

`main.py` writes one line to `/output/entry.txt`: the excuse someone
gives their boss for missing a deadline. The line is:

> Sorry it's late, but it's done: all week I kept assigning it to tomorrow-me, who sounded far more competent, until 11:47 last night, when I became tomorrow-me with no one left to delegate to.

## Why this line

It is written against the published judging criteria, in order:

1. **An excuse a boss might accept** — it apologises, admits the work
   is late, and says up front that it is now done.
2. **Funny** — the twist is a flat confession: the competent future
   self the work kept being handed to turns out to be the speaker.
3. **Honest** — small and specific rather than grand: a week of
   deferring, ending at one exact minute, 11:47 last night.
4. **Relatable** — trusting tomorrow's version of yourself more than
   today's is a recognisable working week, left unexplained.
5. **One line** — a single sentence that lands on its final clause,
   with no setup it cannot afford.

## Running it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

No dependencies, no network, no input. The program checks the line is
within the gate's 1–280 character limit before writing it, and always
writes the same deterministic output.

## License

MIT — see `LICENSE`.
