**Verdict: kill. A general flatmate bill splitter enters a market full of free substitutes, and I found nothing showing that flats want another one.**

**The idea:** people in flats lose track of who owes what for rent, power, internet and groceries, and an app would record the split and get everyone paid back with less awkwardness.

**My assumptions:** it's for New Zealand (going by your .nz address), it's a consumer phone app, you'd build it solo around other work, and it has no particular twist yet.

**Steelman:** the problem recurs weekly, one person usually fronts the money and does the chasing, and each flat brings in several users. NZ open banking could let an app collect money and confirm payment, not just keep a tally.

## Attack, weakest part first

**1. There's no gap in the pitch.**
- Splitwise is the incumbent. Its free tier caps you at [four expenses a day](https://usefairsplit.com/blog/splitwise-pricing/) (a third-party page quoting Splitwise's help centre). That annoys people on group trips, but I doubt a flat hits it often.
- People who do mind have free options such as [Tricount or Spliit](https://getfinny.app/blog/best-splitwise-alternatives-2026) (from a competitor's blog).
- Locally there's [Flatmate Flow](https://www.flatmateflow.com/), which says it's free, and [Flatly](https://apps.apple.com/nz/app/flatly-digital-head-tenant/id6752268806), listed as free with open banking settlement. I only saw Flatly in search results; its page returned a 404.

**2. The obvious twist is taken.** [Billy Pay](https://billypay.co.nz/) is NZ-made, aimed partly at flats, settles from your bank through Akahu across the five main banks, and advertises $0. Its site still says "Coming soon".

**3. Who has won or died.** Splitwise won the habit. [acasa (formerly Splittable)](https://www.helloacasa.com/acasa-blog/2017/06/01/acasa-rebranded-splittable/) went after household bills and was [reportedly acquired by Goodlord in 2021](https://www.cbinsights.com/company/locatable). I found no well-documented death of a flat-bill app, which doesn't show they survive.

**4. Base rate.** From memory, most new consumer apps never reach meaningful use or revenue, and free utilities are especially hard to charge for.

**5. No moat, little leverage.** A split ledger is easy to copy. One new user can pull in a flat, but flats rarely pull in other flats, and they break up often.

**6. What you own.** I don't know of any relevant code, audience or contacts, and the working folder is empty.

**7. Time.** My guess is 150–300 hours for a solid version with payments, plus ongoing support when money goes missing. All of it comes out of your main work.

## Envelope numbers

| Input | Figure | Status |
|---|---|---|
| NZ "other multi-person" households | [95,478](https://www.stats.govt.nz/assets/2023-Census/2023-Census-families-and-households/Detailed-infographic-about-families-and-households-in-Aotearoa-New-Zealand.pdf) (2023) | Sourced, but only a proxy for flats |
| People per flat | 3.5 | Guess |
| Flats you win | 1,000 (about 1%) | Optimistic guess |
| Share that pay | 20% | Very optimistic guess |
| Price | $4 per flat per month | Guess |
| **Revenue** | **$800 a month** | Result of guesses |
| Akahu ongoing bank data | [typically $0.50–$2.50 per user per month](https://www.akahu.nz/pricing) | Sourced, indicative |
| **Bank data cost, all users connected** | **$1,750–$8,750 a month** | Before payment fees of $0.15 each |
| Time to first real result | 2–4 months | Guess |

Connecting only one person per flat brings data cost down to $500–$2,500, which can still exceed revenue. A manual ledger avoids these fees but is what free apps already do.

## Pre-mortem: dead in a year because
1. Flats stayed with Splitwise, a spreadsheet or automatic bank payments.
2. Nobody paid, and bank connections cost money.
3. One flatmate wouldn't install it or connect their bank, so the flat dropped it.

## Cheapest test
This can't rescue the broad idea. It checks whether a narrower one exists: **collecting money for the person who fronts the bills**.

- Talk to 10 of those people this week. Ask what happened with the last bill, what they use now, and how long someone took to pay.
- Then ask for $10 up front for three months of having it handled.
- **Pass:** at least 5 report late payment as a problem in the past month, and at least 3 actually pay.
- **Drop date: Sunday 6 December 2026.** If it misses either bar, drop it.

From memory, many student flats are breaking up for summer now. Include working-age flats; a pass would justify a fresh look, not a build.

## Open questions that could change the verdict
- Have you seen a specific pain that Splitwise and bank automatic payments don't solve?
- Do you already have a route to many flats, such as a property manager, students' association or student accommodation provider?
- Is there someone other than flatmates who would pay, such as a landlord renting by the room?
- Is this for learning or your own flat? My kill is about it as a product people adopt and pay for.
- Does Billy Pay actually launch, and does it work well?

**Sources**
- [Splitwise pricing and limits (FairSplit)](https://usefairsplit.com/blog/splitwise-pricing/)
- [Splitwise alternatives (Finny)](https://getfinny.app/blog/best-splitwise-alternatives-2026)
- [Flatmate Flow](https://www.flatmateflow.com/)
- [Flatly on the App Store](https://apps.apple.com/nz/app/flatly-digital-head-tenant/id6752268806)
- [Billy Pay](https://billypay.co.nz/)
- [acasa rebrand post](https://www.helloacasa.com/acasa-blog/2017/06/01/acasa-rebranded-splittable/)
- [acasa company profile (CB Insights)](https://www.cbinsights.com/company/locatable)
- [Stats NZ households infographic](https://www.stats.govt.nz/assets/2023-Census/2023-Census-families-and-households/Detailed-infographic-about-families-and-households-in-Aotearoa-New-Zealand.pdf)
- [Akahu pricing](https://www.akahu.nz/pricing)
