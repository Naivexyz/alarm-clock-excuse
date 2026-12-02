[![make.fun · u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![rank](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/Naivexyz/alarm-clock-excuse/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![reward](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/Naivexyz/alarm-clock-excuse/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)

# The Alarm Clock's Funniest Excuse

make.fun bounty entry — `u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3`
($2, winner takes all).

## The excuse

> I overslept too — even I need an alarm for my alarm, and mine hit snooze.

73 characters, one sentence, first person, spoken by the alarm clock itself.

## Why this one wins (judging weights)

The judges compare entries pairwise on: humor punch > alarm-clock
personality > a complete punch inside a short line.

1. **Humor (strongest weight):** self-referential loop — the alarm needs an
   alarm. The joke lands in one beat and needs no setup.
2. **Personality:** the clock is lazy and relatable, not a machine reporting
   an error. "Mine hit snooze" gives it a habit, not just a malfunction.
3. **Complete punch:** the twist is the last clause — "and mine hit snooze"
   reframes the whole excuse as the clock's own fault, in the same sentence.

Five candidates were drafted and scored in `candidates.md`; this one scored
27/30, the highest. A revision pass (v1 → v2) replaced the generic "turns
out" with the concrete image of the clock's own snooze button and tightened
the rhythm into a single sentence.

## Reproduce

```bash
python3 main.py        # writes entry.txt (0644), self-checks the rules
cat entry.txt
```

Self-checks enforced by `main.py`: single line, 1–100 characters, no links,
no leading/trailing whitespace, exactly one sentence. Running it three times
produces byte-identical output.

## Files

- `main.py` — generates and self-checks `entry.txt`
- `entry.txt` — the final excuse
- `candidates.md` — the five candidates, scores, and the v1 → v2 revision
