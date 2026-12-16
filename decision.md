# Decision: The Three C's

One or two sentences each. Replace the text after each arrow.

## Level 1 (required)

**Complexity:** Is this job deterministic (rules can do it), semantic (needs to understand meaning), or a judgment call? Did you route it to code or a model, and why?
→ Mostly deterministic: whether a date is a deadline shows up in a small set of words right before it (RSVP, presale, by, closes, deadline), so I routed it to code. It's cheap, instant, and gives the same answer every time; a model would only be worth it for notices phrased in ways a keyword list can't catch.

**Context:** What did your code need to know to tell the presale date apart from the show date?
→ It needed to know what each date was *for*, which comes from the words just before the date in the same sentence. "Presale RSVP lottery drops October 14" has deadline words in front of it; "doors open October 21" doesn't, so that one is the show.

**Criticism:** What would a basic test like `assert len(date) > 0` miss? What should a human still check before the event goes on the calendar?
→ `len(date) > 0` passes as long as *any* date comes back, so it would happily approve the presale date and send 500 people to an empty warehouse a week early; it also can't catch notices that have no event date. A human should still check the date (and time, venue, and any change notices) against the original announcement before it goes on the calendar, especially for wording the keyword list has never seen.

## Level 2 (optional challenge)

**Order matters:** Why does the human check have to run before the rules check?
→

**Cost:** `python router.py` prints how many messages still reach an LLM. What was it before and after your changes?
→

**Your call:** Pick one message you could argue belongs in a different tier. Where did you put it, and why?
→

## Level 3 (optional bonus)

**Escalation:** Which messages escalated to the heavy model? Was the heavy answer worth the extra tokens?
→

**One change:** What did you change (prompt, escalation rule, or model), and what happened to the token totals?
→
