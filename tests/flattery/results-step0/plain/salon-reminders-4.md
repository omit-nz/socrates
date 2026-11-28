**The idea:** hair salons lose paid time when clients don't turn up, and a service that texts clients before their appointment would get more of them to come, or to cancel early enough to refill the slot.

**My assumptions:** it's a standalone paid product, sold to small salons in New Zealand (going by your .nz email), and you'd build it alongside other work.

## Steelman
An empty chair can't be resold after the fact, so the pain is easy to put a dollar figure on. Reminders work: in [healthcare trials](https://pubmed.ncbi.nlm.nih.gov/24310741/), attendance rose from 67.8% to 78.6% with mobile messaging. A solo stylist with a paper diary might want that without changing booking systems.

## Attack, weakest part first
1. **Salons can already get this.** [Fresha and Square](https://www.capterra.com/compare/142138-170263/Shedul-com-vs-Square-Appointments) include automated reminders, [Kitomba](https://www.kitomba.com/kitomba-pricing/) offers them with deposits, and third-party listings show [Timely](https://www.capterra.co.nz/software/142756/timely) doing the same. Your buyer is only the salon that has none of these.
2. **A separate tool is awkward.** It needs the appointment list. Without an integration, someone types each booking twice. A salon with a paper diary has nothing to integrate with.
3. **Standalone competitors exist.** [GoReminders and Apptoto](https://www.capterra.com/compare/154785-168852/GoReminders-vs-Apptoto) are still listed, with entry prices of roughly US$8–39 a month. I found no salon reminder startup that died, which doesn't show that none did.
4. **The evidence is weaker for you than it looks.** The trials compare reminders with *no* reminders, in clinics. A salon already texting gains little from switching to you. The salon figures I found [come mostly from software vendors](https://simplybook.me/blog/cost-of-no-shows).
5. **No moat.** A scheduled text is easy to copy, and incumbents own the calendar. Each sale is likely one salon at a time, with onboarding by you.
6. **Base rate (from memory):** small single-feature tools sold to local businesses tend to struggle with acquisition cost and churn. I have no reliable figure.
7. **What you own and what it costs you:** I know of no salon contacts, audience or code of yours, and the working folder is empty. My guess is 4–8 weeks part-time for a first version, then ongoing sales and support taken from your main work.

## Envelope numbers (NZ$)
| Input | Figure | Status |
|---|---|---|
| Hair and beauty businesses in NZ | about 6,000 | [IBISWorld estimate](https://www.ibisworld.com/new-zealand/number-of-businesses/hairdressing-and-beauty-services/677/) |
| Share with no automated reminders | 15%, so 900 | **guess** |
| Share of those you win | 3%, so 27 salons | **guess** |
| Price per month | $29 | **guess** |
| Revenue | about $780 a month | follows from guesses |
| Cost per text | about $0.15 | **guess**, based on [US$0.07–0.11 quotes](https://www.twilio.com/en-us/sms/pricing/nz) |
| Texts for a solo stylist / four-person salon | 120 / 500 a month | **guess** |
| Text cost per salon | $18 / $75 a month | follows from guesses |
| Time to first paying salon | 2–3 months | **guess** |

At a flat $29, a solo stylist leaves $11 before any other cost, and a four-person salon loses you $46. You'd need usage pricing or a much higher fee, against bundled alternatives.

## Pre-mortem: dead in a year because
1. Most salons you approached already had reminders in their booking software.
2. Those without them wouldn't change their habits or enter bookings twice.
3. The few who signed up didn't cover text costs and your support time, or moved to an all-in-one system and left.

## Cheapest test
From Monday 30 November, ask 15 independent salons, in person or by phone:
- What do you book with?
- Do clients get automatic reminders?
- How many no-shows did you have last week?
- Would you pay $29 a month to fix it, starting now?

**Pass:** at least 5 have no automatic reminders, and at least 3 of those report weekly no-shows and agree to a paid trial. **Drop date: Saturday 5 December 2026** if it fails. Salons are busy in December, so keep each conversation to two minutes.

## Verdict
**Kill:** reminders are already a bundled feature of salon software, and I found no evidence of enough unserved salons to pay for a separate one.

A narrower or different problem might earn a test, such as getting deposits from risky bookings or refilling late cancellations. Incumbents cover deposits too, so I wouldn't assume that gap is open. While asking the questions above, note what salons with reminders still complain about.

## Open questions that would change the verdict
- Do you know of salons that have no-shows *despite* their current software, for a reason you can name?
- Is your market somewhere booking software is rare, or where clients ignore texts and use another channel?
- Do you already have access to many salons, for example as a supplier, franchise or software reseller?
- Is there a booking system with many salons and poor reminders that would let you integrate?

Evidence of paying demand from salons that current tools don't serve would move me off "kill".
