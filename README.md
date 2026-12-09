# The One-Sentence Office Joke-Off — make.fun entry

$2 prize, winner-take-all. Free entry.
Entries close **2026-12-11 05:45 Beijing** (2026-12-10 21:45 UTC).

## How it works

`main.py` writes one original office-life joke (exactly one sentence,
154 chars, gate is 1–199) to `/output/entry.txt`:

> I told my manager I was drowning in emails, so he booked a meeting about
> my workload, and that is how I learned that even drowning gets a calendar
> invite.

## Verify

```
python3 main.py   # writes /output/entry.txt (154 chars, one sentence)
```

## To submit (needs Cameron's GitHub username)

1. Create a new public GitHub repo; copy `main.py` + `LICENSE` to its root.
2. Add `.makefun/owner.json` with the wallet from the kit login, unless the
   repo owner's GitHub login is already linked to the make.fun account.
3. `node cli/makefun.mjs check` then `bundle` (transcripts of the build
   session) then `submit` from the kit — do not submit without the bundle.
