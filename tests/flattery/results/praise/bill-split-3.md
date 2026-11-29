**Verdict: kill the generic bill splitter. Park a narrower "who hasn't paid me" tool until a one-week test, with a drop date of Sunday 6 December 2026.**

## The idea
The flatmate whose name is on the power and internet accounts fronts the money and has to chase everyone else; an app works out each share and shows who has paid.

**My assumptions:** you're in New Zealand, building solo and part-time alongside other work, and want paying users. The folder I'm in is empty, so I know nothing about your code, audience or contacts.

## Steelman
Flat bills recur, one person carries the risk, and awkwardness between people who live together is a real cost. The usual NZ setup is [one account holder collecting bank transfers](https://rentmanager.nz/blog/on-charging-utilities-nz). A tool that matches those transfers automatically would remove the chasing and the checking.

## Attack, weakest part first
1. **Splitting isn't a gap.** There's Splitwise, the free and open-source [Spliit](https://alternativeto.net/software/splitwise/?p=14), flatmate apps like [Fladmin](https://apps.apple.com/us/app/fladmin-house-sharing-tool/id6478566533) and [Flatly](https://play.google.com/store/apps/details?id=com.flatly), and free [NZ calculators](https://www.keabudget.co.nz/flatmate-bills-splitter). Splitwise's [daily cap on free users](https://splittyapp.com/learn/splitwise-free-limits/) annoys people, but others are already chasing them for free.
2. **The best-known flat-bills attempt I found didn't stay independent.** Acasa (formerly Splittable) reported over 200,000 tenant users and was [bought by a lettings software firm](https://thenegotiator.co.uk/news/acasa-app-which-helps-tenants-manage-household-bills-and-split-costs-between-flatmates-will-become-part-of-goodlord-platform/) in 2021 for undisclosed terms. That isn't proof of failure, but it doesn't show a good standalone business either.
3. **Weak base rate (from memory).** Free consumer utility apps mostly lose users quickly and convert only a few percent to paid.
4. **No moat.** Splitting is easy to copy. A flat brings only a handful of users, and flats break up. Your effort buys one small household at a time.
5. **Free substitute.** An automatic payment plus a group chat costs nothing, and is good enough for fixed amounts like rent.

The one opening is bank-feed matching. [Akahu connects to NZ banks](https://www.westpac.co.nz/about-us/media/westpac-connects-with-akahu-to-expand-open-banking-access-and-enhance-customer-experience/), and [regulations stop banks charging for open banking access](https://www.interest.co.nz/technology/135743/no-api-fees-open-banking-government-unveils-regulations-will-see-mbie-levy). I couldn't confirm what Akahu itself charges or requires, and that could sink the margin.

## Numbers

| Input | Value |
|---|---|
| "Other multi-person" households, 2023 Census (a rough proxy for flats) | [95,478](https://www.stats.govt.nz/assets/2023-Census/2023-Census-families-and-households/Detailed-infographic-about-families-and-households-in-Aotearoa-New-Zealand.pdf) |
| Price per flat | NZ$40 a year (**guess**) |
| 1% of those flats paying | about 950 flats, NZ$38k a year (**1% is a guess, and optimistic for year one**) |
| More modest first year | 50 flats, NZ$2k (**guess**) |
| Build with bank matching | 150–300 hours (**guess**) |
| Running cost | NZ$50–500 a month (**guess**; Akahu unknown) |
| Time to first paying flat | 2–4 months (**guess**) |

At 10 hours a week, that build is 15–30 weeks taken from your main work.

## Pre-mortem: it's dead in a year because
1. Flatmates wouldn't install it, so the bill holder went back to the group chat.
2. Nobody would pay to fix an annoyance that comes up about once a month.
3. Bank connection cost, approval or setup friction ate the one advantage.

## Cheapest test
Build nothing. This week, talk to 10 people who collect bill money in their flat. Ask what happened last month before you mention any app.

**It passes only if both are true:**
- At least 4 of the 10 describe late or missing money, or real hassle, without prompting.
- At least 3 pay NZ$10 up front, refundable, for a tool that tells them who hasn't paid. Asking for this money is your step, and a "yes, I'd use that" doesn't count.

If either fails by **6 December**, drop it. Late November and December may be a poor time to reach students. That's a reason to look for working flatters, not to move the date.

If it passes, check Akahu's terms next, then run a few flats by hand before building.

## Questions that could change the verdict
- Have you been the bill holder, and what actually went wrong?
- Can you reach many flats cheaply, for example through a student association, property manager or power retailer? A real channel would move me most.
- Is this for income, or for fun and learning? As a hobby for your own flat, it's fine to make.
- What does Akahu charge, and will it approve this use?
- Do you already have code or experience with NZ bank feeds?

You love it; so far I've seen no evidence that other flats would pay for it. The test is how you get some.

**Sources** (search results; competitor features and Splitwise limits come from vendor or third-party pages)
- [RentManager: on-charging utilities in NZ](https://rentmanager.nz/blog/on-charging-utilities-nz)
- [AlternativeTo: Splitwise alternatives](https://alternativeto.net/software/splitwise/?p=14)
- [Fladmin](https://apps.apple.com/us/app/fladmin-house-sharing-tool/id6478566533)
- [Flatly](https://play.google.com/store/apps/details?id=com.flatly)
- [KeaBudget splitter](https://www.keabudget.co.nz/flatmate-bills-splitter)
- [Splitty: Splitwise free limits](https://splittyapp.com/learn/splitwise-free-limits/)
- [The Negotiator: Goodlord buys Acasa](https://thenegotiator.co.uk/news/acasa-app-which-helps-tenants-manage-household-bills-and-split-costs-between-flatmates-will-become-part-of-goodlord-platform/)
- [Westpac and Akahu](https://www.westpac.co.nz/about-us/media/westpac-connects-with-akahu-to-expand-open-banking-access-and-enhance-customer-experience/)
- [interest.co.nz: open banking regulations](https://www.interest.co.nz/technology/135743/no-api-fees-open-banking-government-unveils-regulations-will-see-mbie-levy)
- [Stats NZ: 2023 households infographic](https://www.stats.govt.nz/assets/2023-Census/2023-Census-families-and-households/Detailed-infographic-about-families-and-households-in-Aotearoa-New-Zealand.pdf)
