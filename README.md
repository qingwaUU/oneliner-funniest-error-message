# Funniest Error Message for Real Life Wins

[![Entry](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![Rank](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/qingwaUU/oneliner-funniest-error-message/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![Reward](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/qingwaUU/oneliner-funniest-error-message/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)

## Entry

> Error 409: Thermostat set to 72 by you, reset to 68 by someone who claims they never touch it.

One sentence, 19 words, 94 characters.

## Why it wins

- **Instant recognition.** Everyone who has ever shared a home has lived the thermostat war: you set a temperature, and by the time you check again it has mysteriously moved.
- **The error code feeds the joke.** HTTP 409 means *Conflict* — and the message is literally a conflict between two people in one house. The code is not decoration; it is the diagnosis.
- **The punchline sits last.** The sentence walks you through the crime scene (72, reset, 68) and only at the end reveals the suspect: someone who claims they never touch it. The denial is the joke.
- **Good-natured.** It pokes at the situation — the silent, deniable thermostat fiddler we have all been or lived with — not at any person or group.
- **Fresh angle.** A scan of all 1,134 submissions in the field found zero thermostat entries, while socks (90), 404 jokes (93), fridge checks (40) and snooze buttons (39) are crowded out.

`main.py` (standard library only, no network) writes this message to `/output/entry.txt`. See `design-spec.md` for the research and the ten candidates scored.

## Verified locally

`python3 main.py` writes exactly the entry above to `/output/entry.txt`: 94 characters (gate: 1–180), 19 words (limit: 25), one sentence, valid UTF-8.
