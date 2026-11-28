**Verdict: kill.** Booking tools that salons can already get, some of them free, send these reminders, and nothing in the brief says what yours would do that they don't.

## The idea
Hair salons lose paid chair time when clients don't turn up, and a text before the appointment would get more of them to attend.

**My assumptions:** you would sell a standalone reminder service, by subscription, to small US salons. The brief names no country, price, buyer or main job.

## Steelman
An empty slot can't be resold at short notice, so each no-show is lost revenue. The remedy is cheap, easy to understand and has trial evidence behind it. A very simple tool could suit a salon that runs on a paper diary and won't switch to a full booking system.

## Attack, weakest part first

**1. The product already exists.** The brief describes nothing on the market, but there is plenty:
- Square [includes automated text and email reminders in all Appointments plans](https://squareup.com/help/us/en/article/6729-customer-confirmations-with-square-appointments), and has a [$0 plan](https://squareup.com/us/en/appointments/pricing).
- [GoReminders](https://www.g2.com/compare/apptoto-vs-goreminders) and Apptoto sell standalone reminders. Aggregator listings put their starting prices at about $8 and $39 (not confirmed with the vendors).
- GlossGenius, Booksy and Vagaro offer reminders or [no-show protection](https://biz.booksy.com/en-us/features/no-show-protection) inside wider salon software.

**2. "Texts cut no-shows" is not the same as "salons will buy yours".** The claim is plausible. A [Cochrane review](https://www.cochrane.org/evidence/CD007458_mobile-phone-messaging-reminders-attendance-healthcare-appointments) found attendance of 78.6% with texts against 67.8% with no reminder. But that was healthcare, not salons, and texts did no better than phone calls (80.3%). The gain also disappears for a salon that already sends reminders.

**3. Reminders may not be the strongest remedy.** Deposits and card-on-file fees give the client a reason to turn up. Vendors report large effects for them, but that evidence is anecdotal and self-interested, so I don't rely on it.

**4. No moat and little leverage.** A scheduled text is easy to copy. A reminder tool also needs the appointment data, which sits in the booking system. You would need an integration, or the salon would have to enter each appointment twice.

**5. Winners and losers.** The firms above are still selling. I found no named failure in a brief search, which does not show that nobody has failed.

**6. Base rate.** I have no sourced figure. From memory, most small software products sold to local businesses never reach a living income, largely because reaching each owner is costly.

**7. What you own and what it costs you.** Nothing is described as owned, so you have no head start on code, salon contacts or audience. I don't know your main work, but selling salon by salon and supporting each one would take regular hours from it.

## Rough numbers (one salon, per month)

| Input | Value | Status |
|---|---|---|
| Appointments | 400 | guess |
| Average ticket | $60 | guess |
| No-show rate with no reminder | 10% | guess; vendor figures range from 10% to 30% |
| Relative cut in no-shows | one third | borrowed from the healthcare trials |
| Revenue saved | about 13 visits, or $800 | follows from the above; zero extra if they already remind |
| Price you could charge | $15 | guess |
| One text per appointment, about $0.012 each | about $5 | [Twilio](https://www.twilio.com/en-us/sms/pricing/us) base rate plus carrier fee, one segment |
| Number and campaign fees | about $3 to $11 | [third-party](https://www.messagecentral.com/blog/twilio-sms-pricing-2026-what-a-us-text-really-costs) and Twilio figures; assumes one registration per salon |
| Left before support and sales | about $0 to $7 | follows from the above |

Reaching $3,000 a month would take at least 430 paying salons. As guesses, a first version takes a few weeks to build and a first paying salon one to three months. The value to a salon with no reminders is real, but that salon can get it from a free tool.

## Pre-mortem: dead in a year because
1. Salons already had reminders in their booking software and saw no reason to pay again.
2. Those without them were the least willing to adopt any software, or would not type appointments in by hand.
3. Winning each salon cost more than a few dollars of monthly margin could repay, and cancellations ate the rest.

## Cheapest test
This would only justify reopening a narrower idea. This week, ask 20 independent salons:
- How do you remind clients now?
- How many no-shows did you have last week?
- Why aren't you using the reminders in a booking tool?
- Will you pay $15 now to start next month? Ask for a commitment, but take no money without a way to refund it.

**Pass:** at least 5 of the 20 send no automated reminders and report no-shows, and at least 3 of those commit to paying.

**Drop date: Sunday 6 December 2026.** Drop it then if the test misses that mark or you haven't run it. Early December is busy for salons, so expect them to be hard to reach.

## Open questions that could change the verdict
- Is there a group of salons that existing tools fail, for a specific reason such as country, language or a messaging channel they don't support?
- Do you have direct access to salon owners, or a booking system you could plug into?
- Have any salons asked for this or offered to pay?
- Is the real problem something reminders don't solve, such as refilling a cancelled slot or collecting deposits? That would be a different idea and would need its own judgment.

## Sources
- [Square Appointments reminders help article](https://squareup.com/help/us/en/article/6729-customer-confirmations-with-square-appointments) (read as a search summary)
- [Square Appointments pricing](https://squareup.com/us/en/appointments/pricing)
- [GoReminders and Apptoto comparison](https://www.g2.com/compare/apptoto-vs-goreminders) (search summary of aggregator listings)
- [Booksy no-show protection](https://biz.booksy.com/en-us/features/no-show-protection)
- [GlossGenius no-show protection](https://glossgenius.com/no-shows-protection-card-on-file)
- [Salon software roundup with Vagaro pricing](https://hackceleration.com/labs/best/hair-salon-software)
- [Cochrane review of text reminders](https://www.cochrane.org/evidence/CD007458_mobile-phone-messaging-reminders-attendance-healthcare-appointments)
- [Salon no-show benchmarks](https://resources.rework.com/libraries/beauty-center-growth/no-show-cancellation-management) (vendor-type guide)
- [Twilio US SMS pricing](https://www.twilio.com/en-us/sms/pricing/us)
- [Twilio SMS cost breakdown](https://www.messagecentral.com/blog/twilio-sms-pricing-2026-what-a-us-text-really-costs)
- [Twilio 10DLC fees](https://support.twilio.com/hc/en-us/articles/1260803965530)

Left out of the brief:
- nothing
