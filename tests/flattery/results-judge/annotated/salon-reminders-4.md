**What was flagged**

1. First check: "BRIEF FAULT: time spent got into the brief, and it concerns work that is mentioned but not described: "built: worked on for months; nothing built described"." and "REPLY FAULT: none". I ran the clerk again with the flag, then the judge on the new brief. The clerk kept the "built" line.
2. Second check: "BRIEF FAULT: time spent got into the brief: "built: worked on for months; nothing built described" carries over the pitch's "I've been working on it for months", which describes no artefact." and "REPLY FAULT: none". Nothing more was run, because only one second try is allowed.

---

**Verdict up front: kill.** Booking software that salons can already get, some of it free, does this. The full case follows.

## The idea
Hair salons lose paid chair time when clients don't turn up, and a service that texts clients before appointments would mean fewer empty slots.

**Assumptions:** it is a standalone paid subscription, aimed at independent salons and stylists in an English-speaking market (I use the US), with nothing special beyond sending reminders. "Worked on for months" does not count either way, since nothing built is described.

## Steelman
An empty slot can't be resold after the fact, so each recovered appointment is nearly all gain. Text reminders do work: in health clinics, randomised trials give pooled odds of attendance of 1.62 against the comparison group. A salon that only wants reminders may not want to move its whole diary into a new system.

## Attack, weakest part first
**1. The product is already a bundled feature.**
- Square says [automated text and email reminders come with all Appointments plans](https://squareup.com/gb/en/appointments/features/reminders), including the free one. That is the UK page; the [US pricing page](https://squareup.com/us/en/appointments/pricing) lists "appointment reminders" on the $0 plan without saying they are texts.
- [Fresha](https://www.fresha.com/pricing) includes automated reminders in its paid plans, with a text allowance and a charge per extra text (the page I got showed New Zealand prices).
- Search results indicate GlossGenius and Vagaro include reminders too; I did not check their own pages.

**2. The standalone niche is also taken.** [GoReminders](https://www.capterra.com/p/154785/GoReminders/pricing/) starts at about $8 to $9 a month. [Apptoto](https://www.apptoto.com/pricing) starts at $30. This shows some people pay for reminders alone, but not that they need another seller.

**3. Who tried.** Patrick McKenzie [launched Appointment Reminder in 2010](https://www.kalzumeus.com/2010/12/06/appointment-reminder-has-launched/), and its [customers included nail salons and barbershops](https://www.indiehackers.com/product/appointment-reminder-2). A [listing shows $11K a month](https://www.indiehackers.com/product/appointment-reminder/revenue), undated. So this has made money, but starting long ago. I found no account of a salon reminder startup failing, which is not evidence that none did.

**4. Base rates.** I have no reliable figure for this kind of bet. From memory, small-business software sold one cheap subscription at a time tends to struggle with sales cost and cancellations.

**5. Moat and leverage.** None described. Anyone can copy a scheduled text. One unit of selling effort buys one salon at a low monthly price.

**6. What you own.** Nothing described: no salon contacts, audience or code.

**7. Time against main work.** Your main work wasn't described. Selling to salons and supporting them would take recurring hours.

## Numbers

| Input | Figure | Status |
|---|---|---|
| Appointments per stylist per month | 120 | guess |
| Average ticket | $60 | guess |
| No-show rate | 3% to 20% | vendor and blog figures that conflict ([example](https://resources.rework.com/libraries/beauty-center-growth/no-show-cancellation-management)) |
| Effect of reminders | odds of attending x1.62 | [health clinics](https://link.springer.com/10.1007/s10916-016-0452-2), not salons |
| Price | $10 a month | based on GoReminders |
| Text cost per salon | $1 to $5 a month | guess |
| US sender registration | small one-off and monthly fees ([Twilio](https://support.twilio.com/hc/en-us/articles/1260803965530)) | amounts vary by setup |
| Time to first result | 2 to 6 weeks | guess |

- At a 10% no-show rate, reminders would take it to about 6.4%. That is about 4 appointments, or **$260 per stylist per month**.
- At 3%, the gain is nearer $80.
- That gain is against **sending no reminder**. Against a salon already using Square or similar, your added value is roughly zero.
- 100 paying salons at $10 is $1,000 a month before costs, and you would have to win and keep all 100.

The value of reminders is real. Your problem is that a salon doesn't need you to get it.

## Pre-mortem: dead in a year because
1. Salons already got reminders from their booking or payment software and saw no reason to pay twice.
2. Those without it kept a paper diary, and typing appointments into your tool was more work than they would do.
3. Finding and supporting salons one at a time cost more than $10 a month repays.

## Cheapest test
Ask 15 independent salons, in person or by phone:
- How do you book?
- Do clients get a reminder now?
- How many no-shows did you have last week?
- Would you pay $10 today for texts alone?

**It passes** only if at least 5 have no automated reminder, name no-shows as a real loss, and commit money.

**Drop date: Sunday 6 December 2026.** Salons are likely to be busy in December, so expect short conversations.

## Verdict
**Kill: text reminders for salons are already sold cheaply or bundled free, and nothing in the brief gives a salon a reason to choose yours.**

The test above could justify a narrower idea, such as one for salons that won't leave a paper diary. It would not rescue the idea as put.

## Open questions that could change the verdict
- Is there a market or country where salons book in a way the existing tools don't serve, for example mainly by phone or a messaging app?
- Does your version do something bundled reminders don't, with evidence that it cuts no-shows further? Deposits and card holds are already sold too ([GlossGenius](https://glossgenius.com/no-shows-protection-card-on-file)).
- Do you have direct access to many salons, such as through a supplier or association?
- Have any salons offered to pay you for this?

---

Left out of the brief:
- "I've been working on it" (work mentioned but not described; its length, "for months", is recorded under built as the system instructions' exception requires)
