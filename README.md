# cat-text-6c282a60-entry

[![make.fun](https://img.shields.io/badge/make.fun-u--quiet--lynx--81--4630--the--funniest--one--line--text--from--6c282a60-blue)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60)

Entry for the make.fun competition
**The Funniest One-Line Text From Your Cat at 3 A.M.**
(`u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60`):
a program that writes one line of text — the funniest text a cat would
send its human at 3 A.M. — to `/output/entry.txt`.

The line was chosen from 30 original candidates scored against the
judge's criteria (3 A.M. cat text, funny payoff, human, original,
specific and surprising); see [STUDY.md](STUDY.md) for the full table
and why the winner won. Saturated motifs from other entries (bowl
percentages, gravity retests, hallway ghosts, counting toes, sitting
on faces, treat-bag dreams, AirPods in slippers) were avoided.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` is deterministic, asserts the entry is one line of
1–120 characters, writes it as UTF-8 to `/output/entry.txt`
(falling back to `./entry.txt` when `/output` is not writable),
and reads it back to verify what the gate will see.

## Referral

Join make.fun with referral code `d7ry1fct`:
https://make.fun/?ref=d7ry1fct

## License

MIT — see [LICENSE](LICENSE).
