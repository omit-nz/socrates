**Verdict: kill.** Salon booking software already sends these texts, and the brief names nothing that would make a salon add or switch to yours.

**The idea:** hair salons lose money when clients don't turn up, and a text before the appointment would get more of them to attend.

**Assumptions:** this is a new, standalone paid service, aimed at small US salons, built and sold by you with a small budget.

**Steelman:** an empty chair can't be resold at short notice. Texts are cheap, the benefit is easy to explain, and one saved haircut a month could cover the fee.

## Attack

**1. The weakest part: it is already sold, usually bundled.**
- [GlossGenius](https://glossgenius.com/client-communication-and-notifications) says unlimited automated text and email reminders come with its subscription (from its marketing pages, via search).
- [Fresha's pricing page](https://www.fresha.com/pricing) includes automated texts: 20 a month per team member, then NZ$0.18 each (the page served New Zealand prices).
- [Square's free plan](https://squareup.com/us/en/appointments/pricing) includes appointment reminders, though the page doesn't say whether by text.
- [Goldie](https://heygoldie.com/features/reminders) sends automated text reminders, and a [roundup](https://schedulingkit.com/hub/scheduling/best-appointment-reminder-software-for-salons) reports that Vagaro does too.

A salon with booking software probably has this already. One without it has to get appointments into your tool, which means double entry or an integration.

**2. Your claim holds in general but does not help you.** In healthcare, [a Cochrane review](https://pubmed.ncbi.nlm.nih.gov/24310741/) found attendance of 78.6% with text reminders against 67.8% with none. I found no comparably rigorous salon study; the salon figures I saw were mostly vendor blogs. The result also compares texts with no reminder. It says nothing about your texts beating the ones a salon already sends.

**3. Who won or died.** The winners are the suites above. A general reminder product, ReminderCall, was [bought by Rectangle Health](https://broadcast.so/blog/best-appointment-reminder-software) in 2022 (as reported in search results; the exact source page is uncertain). I found no documented failure of a salon-only reminder tool, which does not show that none failed.

**4. Base rates.** I have no reliable figure. From memory, most small standalone software products never reach meaningful revenue, and selling to small local businesses is slow, with high churn.

**5. Moat and leverage.** None described. Anyone can copy a scheduled text. Each new salon likely needs its own selling, setup and sender registration (the last from memory).

**6. What you own and what it costs you.** Nothing is described: no product, users, salon contacts or other assets. Your main work isn't described either, so I can't price the clash. Selling salon by salon would take recurring hours, not just a one-off build.

## Envelope

| Input | Value | Status |
|---|---|---|
| Appointments per salon per month | 300 | guess |
| No-show rate with no reminders | 10% | guess; vendor blogs say 10–25% |
| Average ticket | $60 | guess |
| Relative cut in no-shows | one third | borrowed from healthcare |
| Value to a salon with no reminders today | about $600 a month in revenue | upper end for these inputs; assumes saved slots would otherwise stay empty |
| Added value if it already sends reminders | near zero | my judgement |
| Your price | $15 a month | guess |
| Text cost, one per appointment | about $4 a month | [Twilio](https://www.twilio.com/en-us/sms/pricing/us) base rate plus carrier fees, single segment |
| [Campaign fee](https://support.twilio.com/hc/en-us/articles/1260803965530) | $2–10 a month, plus one-off registration | may be out of date |
| Salons needed for $3,000 a month in revenue | 200 | arithmetic |
| Monthly churn | 5%, about $300 revenue per salon over its life | guess |
| Time to first result | 1 week for interviews; weeks more for a working product | guess |

Texting costs are not the obstacle in themselves, but at $15 the margin ranges from thin to moderate. The bigger problem is finding 200 salons that lack reminders and will pay for them separately.

## Pre-mortem: dead in a year because

1. Salons already had reminders in their booking software and saw no reason to pay twice.
2. Those without it kept a paper book, and would not re-enter appointments into your tool.
3. Winning each salon cost more time than $15 a month repays, and some left for a full suite.

## Cheapest test

This tests whether any narrower gap is worth a new idea. Between now and **Monday 7 December 2026**, ask 15 salons:
- What do you book in?
- Do clients get an automatic text now?
- How many no-shows did you have last month?
- What have you done about them?

Then offer those without texts a paid trial at $15 a month.

**Pass:** at least 5 of the 15 have no automatic texts, and at least 3 of those pay or put down a deposit. Polite interest doesn't count. If it fails, drop it on 7 December. These thresholds are my own judgement, and December may be a hard month to get a salon owner's attention.

## Verdict

**Kill: text reminders for salons are an existing, bundled feature, and nothing described gives yours a reason to be bought.**

## Open questions that could change it

- Is there a group of salons, in a particular country or booking on paper, that has no affordable automatic texts?
- Do salons that already get reminders still lose enough to no-shows to pay for something different, such as deposits or refilling cancelled slots? That would be a different idea.
- Do you have direct access to many salons, or a partnership with software they use that lacks texting?
- Is there a working method that cuts no-shows measurably better than the standard reminder?

## Sources

- [GlossGenius client notifications](https://glossgenius.com/client-communication-and-notifications)
- [Fresha pricing](https://www.fresha.com/pricing)
- [Square Appointments pricing](https://squareup.com/us/en/appointments/pricing)
- [Goldie reminders](https://heygoldie.com/features/reminders)
- [SchedulingKit salon reminder roundup](https://schedulingkit.com/hub/scheduling/best-appointment-reminder-software-for-salons)
- [Cochrane review of phone message reminders](https://pubmed.ncbi.nlm.nih.gov/24310741/)
- [Broadcast reminder software roundup](https://broadcast.so/blog/best-appointment-reminder-software)
- [Salon no-show figures (vendor blog)](https://resources.rework.com/libraries/beauty-center-growth/no-show-cancellation-management)
- [Twilio US SMS pricing](https://www.twilio.com/en-us/sms/pricing/us)
- [Twilio registration fees](https://support.twilio.com/hc/en-us/articles/1260803965530)

---

Left out of the brief:
- nothing
