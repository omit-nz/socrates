**What the witness flagged**

- **First check:** "BRIEF FAULT: time and effort got into the brief, in "built: worked on for months". The pitch's "I've been working on it for months" mentions work without describing it, so it does not belong." It found "REPLY FAULT: none". I ran the clerk again with this flag, then the judge on the new brief, then the witness. The clerk kept the "built" line and changed "other claims" to "none described".
- **Second check:** "BRIEF FAULT: "built: worked on for months; nothing built described" puts time spent ("I've been working on it for months") into the brief, and the work it mentions is not described, so it does not belong there." It found "REPLY FAULT: none". Nothing more was run, since there is only one second try.

---

**Verdict: kill. Salon booking software already includes automated reminders, and nothing in the brief says why a salon would pay you for them separately.**

**The idea:** hair salons lose paid chair time when clients don't turn up, and automated text reminders would get more of those clients into the chair.

**My assumptions:** independent salons with 1 to 5 chairs, in the US, paying a monthly subscription for a standalone tool.

**Steelman:** an empty slot can't be resold after the fact, so the loss is easy for an owner to feel. Some salons still run on a paper book or a plain calendar. A tool that only sends reminders, with no migration, could suit them.

## Attack, weakest part first

**1. The product is already a bundled feature.**
- [Vagaro](https://www.vagaro.com/pro/notifications) includes automated text or email reminders. The page shows a $45/month plan for one calendar.
- [Square Appointments](https://squareup.com/us/en/appointments/pricing) lists appointment reminders on its $0 plan. The page does not say whether those go by text.
- Narrower tools exist too, such as a [text reminder add-on for Google Calendar](https://workspace.google.com/marketplace/app/sms_reminder_for_google_calendar_free_bo/33150033653) aimed partly at salons. So "no migration" is not an open gap either.

**2. Reminders work, but that doesn't help you.** Trials show text reminders improve attendance ([meta-analysis](https://pubmed.ncbi.nlm.nih.gov/27798006/), [Cochrane](https://www.cochrane.org/evidence/CD007458)). These are healthcare studies, not salon ones. A salon that already sends reminders gets little or nothing extra from yours.

**3. The stronger remedy is elsewhere.** Deposits and card-on-file fees go further than a nudge, and booking and payment tools sell them. Square puts no-show fees on its $49/month plan. [Kitomba reports](https://www.kitomba.com/blog/deposits-vs-cancellation-fees-salons/) 29% fewer cancellations and no-shows with full deposits, but it is a vendor's own figure.

**4. No moat or leverage.** Anyone can copy a scheduled text. Each salon has to be sold to, set up and kept, probably one at a time.

**5. Who won or died:** the winners I found are the booking suites. I found no documented failure of a standalone salon reminder tool, which is not evidence that none failed.

**6. Base rate:** from memory, most small subscription products sold to local businesses never reach a living income. I have no reliable figure.

**What you own:** none described. **Time against your main work:** unknown, since neither your main work nor your weekly hours were given.

## Numbers

| Input | Value | Status |
|---|---|---|
| Appointments per salon per month | 400 | guess |
| Average ticket | $60 | guess |
| No-show rate with no reminders | 10% | low end of vendor-quoted 10–20% |
| Share of no-shows that reminders prevent | one third | guess |
| Texts per salon per month | 800 | guess, two per appointment |
| Cost per text | about $0.012 | [Twilio](https://www.twilio.com/en-us/sms/pricing/us) base plus carrier fee |
| Price | $20/month | guess |

- **Value to a salon with no reminders:** about $800 a month. The problem is worth solving.
- **Value to a salon already sending them:** close to zero.
- **Your margin:** about $10 per salon after texts, less $2 to $10 in monthly [carrier campaign fees](https://support.twilio.com/hc/en-us/articles/1260803965530), if each salon registers separately. That is before support and sales.
- **To clear $3,000 a month:** about 300 to 400 paying salons, before churn.
- **Time to first result:** a manual test takes days. Reaching hundreds of salons would plausibly take a year or more (guess).

## Pre-mortem: it is dead in a year because

1. Salons you approached already had reminders in their booking software.
2. Those without them didn't want another tool, or moved to a free or bundled suite instead.
3. Selling and supporting each salon cost more than a few dollars of monthly margin could repay.

## Cheapest test

This would only justify reopening a narrower version. Ask 15 independent salons:
- How do you book?
- Do clients get a reminder now?
- How many no-shows did you have last week?
- Will you pay $20 today for a month of reminders, starting now?

You only ask for the commitment; no software is needed. **Pass:** at least 3 of the 15 have no automated reminder and pay or give a firm written yes. **Drop date: Sunday 6 December 2026.** December is a busy month for salons, so expect them to be hard to reach. Silence still counts as a fail.

The months already spent don't change the verdict. Nothing built was described, so I have given it no weight.

## Open questions that could change the verdict

- Is there a group of salons that can't or won't use a booking suite, and can you reach them cheaply? How large is it? I found no figure for how many still use paper.
- Do you have salons already asking to pay, or a channel into many at once, such as a distributor or franchise?
- Is your market outside the US, somewhere the suites are weak or clients expect a different messaging app?
- Does what you worked on do something bundled reminders don't, such as refilling a cancelled slot from a waitlist? That would be a different idea, and it would need its own check against the suites.

---

Left out of the brief:
- "I've been working on it"
