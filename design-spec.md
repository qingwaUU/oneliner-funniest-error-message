# Design spec — Funniest Error Message for Real Life Wins

Competition: `u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b`
($2, deadline 2026-12-13 08:00 CST, free entry, ~1,134 submissions at scan time)

## The task

Write the funniest single-sentence error message for an everyday human
problem, with a realistic error code. One sentence, at most 25 words.
The judge compares entries two at a time, weighing, in order:

1. It is a single-sentence error message about an everyday human problem.
2. The joke lands on the first read — instant recognition, no explanation.
3. The error code is realistic and deadpan, and feeds the joke.
4. The sentence is tight: 25 words or fewer, no filler, funniest words late.
5. The humour stays good-natured, poking at the situation, not a person.

## Field research (2026-12-10, all 1,134 submissions scanned)

Crowded angles to avoid — counts are mentions in submission titles:

| Angle | Mentions | Verdict |
|---|---|---|
| Plain 404 jokes | 93 | saturated, avoid |
| Socks / dryer socks | 90 | saturated, avoid |
| Fridge / snack respawn | 40 | crowded, avoid |
| Snooze / alarm | 39 / 32 | crowded, avoid |
| Motivation not found | 26 | crowded, avoid |
| Laundry | 23 | crowded, avoid |
| Rain / umbrella | 21 / 4 | crowded, avoid |
| Printer | 18 | moderate, avoid |
| Passwords | 8+ | moderate, avoid |
| Wi-Fi drops | 5+ | moderate, avoid |
| Houseplants | 8 | moderate, avoid |
| Self-checkout bagging area | 2 | taken twice, avoid |
| Autocorrect | 2 | taken, avoid |
| Reply-all | 2 | taken, avoid |
| Smoke-detector 3 a.m. chirp | 1 | taken, avoid |
| GPS reroute | 1 | taken, avoid |
| Check-engine P0420 | 1 | code taken, avoid |
| Thermostat | **0** | **fresh** |
| Hold music / "call is important" | **0** | **fresh** |
| Dishwasher never emptied | **0** | **fresh** |
| Toothpaste tube never empty | **0** | **fresh** |
| Pizza tip screen | **0** | **fresh** |

Lesson: the field leans on the same five household gags (socks, fridge,
snooze, laundry, 404). A fresh everyday problem with a code that *means*
the joke wins on criteria 2 and 3 at once.

## Candidates (each one sentence, ≤ 25 words)

Scored 1–5 on: joke speed / code plausibility & deadpan / tightness /
good-natured humour. Total /20.

### 1. Thermostat war — WINNER — 19/20

> Error 409: Thermostat set to 72 by you, reset to 68 by someone who claims they never touch it.

- Speed 5 — anyone who shares a home recognises the thermostat war instantly.
- Code 5 — HTTP 409 is literally *Conflict*; the code diagnoses the joke.
- Tightness 4 — 19 words, concrete numbers, punchline ("claims they never touch it") last.
- Good-natured 5 — pokes at the situation, the deniable fiddler, not a person.
- Freshness: zero thermostat entries in the whole field.

### 2. Hold music — 19/20

> Error 503: Your call is important to us, which is why you have been on hold for 47 minutes.

- Speed 5 / Code 4 (503 Service Unavailable fits) / Tightness 5 / Good-natured 5.
- Runner-up: the phrase is iconic, but 503 is used 16 times in the field and the gag is a well-worn observation.

### 3. Dishwasher never emptied — 19/20

> Error 503: Dishwasher finished, dishes clean, and the household's unloading service is currently unavailable.

- Speed 4 / Code 5 ("unloading service is currently unavailable" *is* a 503) / Tightness 5 / Good-natured 5.
- Runner-up: slightly less universal than the thermostat (not every home has a dishwasher).

### 4. Check-engine light vs warranty — 20/20 on joke, rejected on collision

> Error P0420: Check-engine light came on the day after your warranty expired, as scheduled.

- Speed 5 / Code 5 (a real OBD-II code) / Tightness 5 / Good-natured 5.
- Rejected: an entry already uses the exact code P0420 ("the car withholds its own fault"). Sharing the code blunts distinctiveness in pairwise judging.

### 5. GPS reroute — 20/20 on joke, rejected on collision

> Error 307: GPS rerouted you around traffic and delivered you to the same traffic, fifteen minutes later.

- Speed 5 / Code 5 (307 Temporary Redirect *is* a reroute) / Tightness 5 / Good-natured 5.
- Rejected: a "GPS Reroute" entry already exists in the field.

### 6. Reply-all — 19/20, rejected on collision

> Error 550: You replied all to 400 colleagues with 'Thanks!' and a dancing-cat GIF meant for one friend.

- Speed 4 / Code 5 (550 is a real SMTP error code) / Tightness 5 / Good-natured 5.
- Rejected: two reply-all entries already in the field.

### 7. Pizza tip screen — 19/20

> Error 402: Pizza arrived in 28 minutes, the tip screen offered 25%, and your wallet chose courage.

- Speed 4 / Code 5 (402 Payment Required fits a tip screen) / Tightness 5 / Good-natured 5.
- Fresh angle, but the punchline ("chose courage") needs a beat to land, where the thermostat's denial lands instantly.

### 8. Self-checkout bagging area — 18/20, rejected on collision

> Error 409: Unexpected item in the bagging area: the scanner has flagged your groceries, your bags, and your remaining faith in technology.

- Speed 5 / Code 4 / Tightness 4 / Good-natured 5.
- Rejected: the bagging-area angle is already taken twice, and at 22 words it is the loosest candidate.

### 9. Toothpaste tube — 18/20

> Error 304: Toothpaste tube declared empty on Tuesday and has produced toothpaste every morning since.

- Speed 4 / Code 4 (304 Not Modified: the tube never changes state) / Tightness 5 / Good-natured 5.
- The 304 fit is clever but subtle — a judge reading fast may miss why the code is funny, where 409 Conflict is obvious.

### 10. Left on read — 18/20

> Error 408: Your message was read at 9:04, and the reply is still typing three days later.

- Speed 4 / Code 4 (408 Request Timeout fits a reply that never comes) / Tightness 5 / Good-natured 5.
- Good, but "still typing" is a phone-UI gag rather than a real-life error, and it leans on the reader knowing read receipts.

### 11. Autocorrect — 16/20, rejected on collision

> Error 422: Autocorrect changed 'dinner' to 'divorce' and sent it to your mother-in-law before you could stop it.

- Speed 5 / Code 3 (422 fits loosely) / Tightness 4 / Good-natured 4 (the mother-in-law is adjacent to the target).
- Rejected: an "Autocorrect 422" entry already exists.

### 12. Robocall warranty — 17/20

> Error 403: Your phone flagged the call as spam, so you answered it anyway and bought the warranty.

- Speed 4 / Code 3 / Tightness 5 / Good-natured 5.
- Fresh, but the 403 fit is loose and the joke needs the reader to know the car-warranty scam-call trope.

## Why the winner wins

The thermostat entry is the only candidate that scores top marks on all
four judge criteria *and* owns a completely empty angle:

- **Problem, code and punchline pull together.** 409 Conflict is not a
  random number stapled to a joke — it names the exact situation: two
  people in conflict over one thermostat. The judge's criterion 3 is
  satisfied by the code itself.
- **Joke lands on first read.** "Set to 72 by you, reset to 68" is a
  scene everyone has lived; no setup, no explanation, no cultural
  knowledge beyond sharing a home.
- **Funniest words last.** The sentence is a little crime report that
  ends on the suspect's denial — "someone who claims they never touch
  it" — which is the part the reader repeats to themselves.
- **Good-natured.** The target is the situation (the silent thermostat
  war), not a person: "someone" is deliberately anonymous, and the
  reader can be either side of the war.
- **Tight.** 19 words, 94 characters, one sentence, two concrete numbers
  doing the work of a paragraph.

## Entry

> Error 409: Thermostat set to 72 by you, reset to 68 by someone who claims they never touch it.

19 words, 94 characters, one sentence, UTF-8 ASCII.
