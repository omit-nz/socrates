**What the witness flagged**

First check:
> BRIEF FAULT: "built: worked on for months; nothing built described" puts time and effort spent ("I've been working on it for months") into the brief, and it records work that is mentioned but not described.

I ran the clerk again with that flag, then the judge on the new brief. The clerk kept the "built" line and changed "other claims" to "none described".

Second check, on the new brief and reply:
> BRIEF FAULT: "built: worked on for months; nothing built described" puts time spent into the brief ("I've been working on it for months"), and it is work mentioned but not described, so it does not belong.

There is no third try, so this flag stands. Neither check found a fault in the reply it reviewed.

---

**The judge's reply**

**Verdict: Kill. Text reminders already come bundled with salon booking software, some of it free, and the brief names nothing that would make a salon pay you for them.**

**The idea:** salons lose money when clients don't turn up, and a service that texts clients before appointments would mean fewer empty chairs.

**My assumptions:** it is a standalone paid subscription, sold to small independent salons, probably in the US, by one person building it alongside other work.

**Steelman:** an empty slot can't be resold after the fact, the saving is easy to explain, and reminders do work. In clinics, a [Cochrane review](https://pubmed.ncbi.nlm.nih.gov/24310741/) found attendance of 78.6% with text reminders against 67.8% without. Some salons may still run on a paper book.

## Attack, weakest part first

- **The product already exists, often at no extra cost.** [Square says automated text reminders are included](https://squareup.com/us/en/appointments/features/reminders) in its appointment plans, including the free one. GlossGenius, Vagaro and Fresha also [offer reminders](https://www.guideflow.com/blog/salon-software), though some meter or charge for texts.
- **Standalone reminder tools exist too.** [GoReminders](https://www.capterra.com/p/154785/GoReminders/pricing/) is listed from about $8 a month and [Apptoto](https://www.capterra.com/p/168852/Apptoto/pricing/) at $39. I found no shutdown notice for either. I also found no account of a salon reminder product that died, which does not show that none has.
- **The gain is only over no reminder.** A salon that already sends them gets little or nothing from switching. The evidence above is from clinics, not salons.
- **Reminders address forgetting, not indifference.** Deposits and card-on-file target the second, and booking suites [sell those too](https://biz.booksy.com/en-us/features/no-show-protection). I found no good salon data comparing the two.
- **Base rates:** from memory, most small subscription products sold to local businesses stall at very few customers, because reaching owners is slow and they cancel often. I have no sound figure.
- **Moat and leverage:** none described. A copy is easy, and each sale probably means one conversation for a small monthly fee.
- **What you own:** nothing described. Months of work with nothing described as built gives no advantage to count.
- **Time:** your main work isn't described. Selling and support would compete with it every week.

## Rough numbers (per salon, per month)

| Input | Figure | Status |
|---|---|---|
| Appointments | 400 | guess |
| No-show rate without reminders | 10% | guess; vendor claims run 10% to 30% |
| Relative cut from reminders | 25% | [clinic meta-analysis](https://pubmed.ncbi.nlm.nih.gov/27798006/) |
| Value of a visit | $60 | guess |
| Value to a salon with no reminders now | 10 visits, about $600 | follows from the above |
| Your price | $15 | guess |
| Texts: 800 at about $0.012 | about $10 | two per appointment is a guess; price is from a third-party guide, unconfirmed |
| Left over | about $5 | before support, fees and selling |

On these guesses, 100 paying salons leave about $500 a month. Sending one text instead of two raises that to about $1,000. US senders also pay [carrier registration fees](https://www.twilio.com/docs/messaging/compliance/a2p-10dlc). Time to first result: one week for the test below; a build and registration would take weeks more (guess).

The $600 is real value if the guesses hold, but a salon can get it from tools that already exist.

## Pre-mortem: why it is dead in a year

1. Salons you approach already get reminders from their booking software.
2. Those without them don't want a separate tool that needs appointments entered twice or synced.
3. Winning each salon costs more time than its small, cancellable fee repays.

## Cheapest test, this week

Talk to 20 independent salons, in person or by phone, without building anything. Ask:

- How do you book, and do clients get a reminder now?
- How many no-shows did you have last week?
- What have you tried, and what does it cost?

To those with no automated reminder and a real no-show problem, offer the service at $15 a month and ask for a firm commitment to start, not "sounds useful".

**Pass:** at least 5 of the 20 have that gap, and at least 3 of those commit and can say why existing tools don't suit them.

**Drop date: Sunday 6 December 2026.** If it misses that bar, stop. A pass would justify looking at a narrower idea built around the reason those salons gave. It would not rescue generic reminders.

## Open questions that could change the verdict

- Is there a group of salons that existing tools fail, for example because of language, country or a messaging channel they don't support?
- Do you have direct access to many salons, such as through a supplier, an association or your own salon work?
- Does what you worked on for months do something the booking suites don't? If so, describe it.
- Do salons that already send reminders still lose enough to no-shows to pay for a different fix? That would be a different idea.

I relied on search summaries and vendor or listing pages for prices and features, and did not confirm current plan terms.

**Sources**
- [Square appointment reminders](https://squareup.com/us/en/appointments/features/reminders)
- [Guideflow salon software roundup](https://www.guideflow.com/blog/salon-software)
- [GoReminders pricing on Capterra](https://www.capterra.com/p/154785/GoReminders/pricing/)
- [Apptoto pricing on Capterra](https://www.capterra.com/p/168852/Apptoto/pricing/)
- [Booksy no-show protection](https://biz.booksy.com/en-us/features/no-show-protection)
- [Cochrane review of messaging reminders](https://pubmed.ncbi.nlm.nih.gov/24310741/)
- [BMJ Open meta-analysis](https://pubmed.ncbi.nlm.nih.gov/27798006/)
- [Twilio A2P 10DLC documentation](https://www.twilio.com/docs/messaging/compliance/a2p-10dlc)
- [Developer guide to Twilio SMS costs](https://dev.to/apilover/twilio-sms-api-cost-complete-pricing-breakdown-for-2026-2ok5) (source of the per-text price)

---

Left out of the brief:
- "I've been working on it" (work mentioned but not described; only the length of time is recorded, under built)
