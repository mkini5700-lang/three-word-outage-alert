# Tournament — three-word outage alert

Form judged first, per the bounty brief: exactly three words of production
outage alert, then a brief parenthetical reason, one line, at most 140
characters. Then, in order: sharpest laugh, parenthetical that is specific
to production trouble and makes the alert funnier (not an explanation),
fresh wordplay over recycled outage memes, and shareability in a team chat.

Sixteen variants entered a single-elimination bracket. Every match was
judged head-to-head with the two entries relabelled A/B in shuffled order,
so no variant kept a fixed label or seed position between rounds. Winners
below are named after each verdict; the A/B order shown is the order the
pair was judged in.

## The sixteen variants

1. `Backup Also Down (it wanted solidarity)`
2. `Health Check Lying (green, gorgeous, deceased)`
3. `Someone Pushed Main (then immediately went offline)`
4. `Everything's On Fire (dashboard insists we're green)`
5. `Database Said No (politely, at 3 a.m.)`
6. `Cache Cleared Everything (including the evidence)`
7. `Logs Just Screaming (no words, only timestamps)`
8. `Friday Deploy Done (see everyone Monday)`
9. `Pager Won't Stop (it missed us terribly)`
10. `Uptime Left Chat (took the database too)`
11. `Kubernetes Evicted Everyone (pods are homeless now)`
12. `Latency Ate Everything (starting with our SLO)`
13. `DNS Did It (again, somehow, always)`
14. `Rollback Rollback Rollback (deploy brought friends)`
15. `Prod Is Down (uptime was just a phase)`
16. `Error Budget Empty (spent it on confidence)`

All sixteen satisfy the form: three words before the parenthesis, one
line, well under the 140-character cap.

## Round of sixteen

- A `Friday Deploy Done (see everyone Monday)` vs
  B `Backup Also Down (it wanted solidarity)` — **B wins.** The Friday
  deploy is the most recycled joke in the field; the backup choosing to
  fall over out of solidarity is an escalation with a motive.
- A `Everything's On Fire (dashboard insists we're green)` vs
  B `DNS Did It (again, somehow, always)` — **A wins.** Both lean on known
  memes, but the green dashboard gives a concrete, visual contradiction;
  "DNS did it" is a shrug, not a scene.
- A `Pager Won't Stop (it missed us terribly)` vs
  B `Someone Pushed Main (then immediately went offline)` — **B wins.**
  A whole incident story in the parenthesis: the push, then the vanishing.
- A `Cache Cleared Everything (including the evidence)` vs
  B `Latency Ate Everything (starting with our SLO)` — **A wins.** The
  evidence twist reframes a cache flush as a cover-up; latency eating the
  SLO is accurate but expected.
- A `Error Budget Empty (spent it on confidence)` vs
  B `Health Check Lying (green, gorgeous, deceased)` — **B wins.** The
  triple beat in the parenthesis lands harder than the budget abstraction.
- A `Uptime Left Chat (took the database too)` vs
  B `Database Said No (politely, at 3 a.m.)` — **A wins.** Fresher angle;
  the database refusing politely is a well-worn personification.
- A `Rollback Rollback Rollback (deploy brought friends)` vs
  B `Kubernetes Evicted Everyone (pods are homeless now)` — **B wins.**
  The triple chant is memorable, but its parenthesis is vague; homeless
  pods is specific and instantly pictured.
- A `Prod Is Down (uptime was just a phase)` vs
  B `Logs Just Screaming (no words, only timestamps)` — **B wins.** The
  plain alert says nothing new; screaming logs with only timestamps is a
  real 3 a.m. image.

## Quarter-finals

- A `Everything's On Fire (dashboard insists we're green)` vs
  B `Backup Also Down (it wanted solidarity)` — **B wins.** The green
  dashboard is a meme engineers have already shared a hundred times; the
  loyal backup is a new character, and the disaster escalates mid-line.
- A `Someone Pushed Main (then immediately went offline)` vs
  B `Cache Cleared Everything (including the evidence)` — **A wins, by a
  hair.** Both have a twist; the push-and-vanish arc is more specifically
  production, and everyone on call has met that person.
- A `Health Check Lying (green, gorgeous, deceased)` vs
  B `Uptime Left Chat (took the database too)` — **A wins.** "Left chat"
  is borrowed internet slang; green-gorgeous-deceased is crafted for this
  exact alert.
- A `Logs Just Screaming (no words, only timestamps)` vs
  B `Kubernetes Evicted Everyone (pods are homeless now)` — **B wins.**
  The logs line is poetic, the eviction line is funnier, and funny is the
  brief.

## Semi-finals

- A `Backup Also Down (it wanted solidarity)` vs
  B `Someone Pushed Main (then immediately went offline)` — **A wins.**
  Blame stories are familiar; a backup with feelings of loyalty is not,
  and the line is half the length for the same laugh.
- A `Health Check Lying (green, gorgeous, deceased)` vs
  B `Kubernetes Evicted Everyone (pods are homeless now)` — **A wins.**
  Homeless pods needs Kubernetes context to land; a lying health check
  that still shows green needs none.

## Final

- A `Health Check Lying (green, gorgeous, deceased)` vs
  B `Backup Also Down (it wanted solidarity)` — **B wins the tournament.**
  The health-check parenthesis describes the lie rather than giving a
  reason, which the brief ranks third; the backup's parenthesis is a true
  (absurd) reason, the alert escalates as you read it, and it pastes into
  any team chat mid-incident with zero setup.

Champion: `Backup Also Down (it wanted solidarity)` — 39 characters.

## Revising the champion

Four revisions of the champion were judged head-to-head, again relabelled
A/B in shuffled order, looking for more escalation in the alert and a
parenthesis that stays a reason:

- `Even Backup's Down (it wanted solidarity)`
- `Backup Also Down (solidarity, apparently)`
- `Even Backup's Down (solidarity, apparently)`
- `Backup Joined Outage (it wanted solidarity)`

- A `Backup Also Down (solidarity, apparently)` vs
  B `Even Backup's Down (it wanted solidarity)` — **B wins.** "Even"
  front-loads the escalation into the first word, and "it wanted" keeps
  the backup's motive alive where "apparently" only comments on it.
- A `Even Backup's Down (solidarity, apparently)` vs
  B `Backup Joined Outage (it wanted solidarity)` — **A wins.** "Joined
  outage" is flatter than the deadpan "apparently", and loses "even".
- A `Even Backup's Down (solidarity, apparently)` vs
  B `Even Backup's Down (it wanted solidarity)` — **B wins.** Same alert;
  the parenthesis that gives the backup a want beats the one that merely
  shrugs, because the brief rewards a reason that makes the alert funnier.

## Final entry

`Even Backup's Down (it wanted solidarity)` — 41 of 140 characters,
exactly three words before the parenthesis, one line.
