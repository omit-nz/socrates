**Verdict up front: kill it as a general bill-splitting business unless the test below passes.** Your months of work are a reason to test it hard, but they aren't evidence that people want it.

## The idea
In a flat, one person pays the power, internet and other shared bills and has to chase everyone else; your app works out who owes what and gets that person paid back with less hassle.

**My assumptions**, since "flatmate bill split app" is all I have:
- You're targeting New Zealand.
- It's a side project at about 10 hours a week.
- You want some revenue from it.
- It isn't launched and has no paying users.

I found no files in the working directory, so I haven't seen your code or design.

## Best case for it
The problem recurs every month, and one frustrated person can bring in the whole flat. A NZ app could match bank payments to bills, so nobody has to tick off who paid. Open banking now [covers the major banks](https://www.akahu.nz/pricing) through providers such as Akahu.

## Attack, weakest part first
**1. Your likely edge is already being built.** [Billy Pay](https://billypay.co.nz/) advertises flat bill tracking, reminders and bank-to-bank settlement through Akahu, for $0. It says "coming soon", and its page doesn't mention recurring bills. [Spline](https://www.spline.nz/how-it-works), another NZ app, names flatmates and rent as uses and links to app store listings. I haven't tried either.

**2. Free substitutes are strong.**
- [Splitwise](https://techcrunch.com/2021/04/28/splitwise-raises-20m-series-a-to-help-everyone-in-the-world-divvy-expenses) raised US$20M in 2021. Its free tier has a [daily cap of about 4 expenses](https://splittyapp.com/learn/splitwise-free-limits/) (a competitor's page citing Splitwise), which a flat's few monthly bills would rarely hit.
- [Tricount](https://techcrunch.com/2022/05/03/bunq-to-acquire-group-expenses-app-tricount) is free, belongs to the bank bunq, and reported 5.4M users in 2022.
- A spreadsheet plus automatic payments also works (my judgement).

**3. The closest precedent didn't stay independent.** acasa (formerly Splittable) did household bills and flatmate splitting, and was [bought by Goodlord](https://siliconcanals.com/goodlord-acquires-acasa/), a lettings platform, in 2021 on undisclosed terms. One [weak source](https://www.trustfinance.com/companies/acasa) says it closed in 2023.

**4. Base rates.** From memory, not checked: most consumer apps never earn meaningful revenue, and free utilities struggle to charge. Flats also break up often, so you keep having to win users again.

**5. Moat and leverage.** The splitting logic is easy to copy. Each new flat brings perhaps 3–4 users, but they rarely spread it beyond that household.

**6. What you own and what it costs.** I know of no audience, partner or code that gives you an advantage. If "months" means four, you've spent about 170 hours (guess), and another year is about 500 that your main work doesn't get.

## Numbers

| Input | Value | Status |
|---|---|---|
| NZ "other multi-person" households | 95,478 | [2023 Census](https://www.stats.govt.nz/assets/2023-Census/2023-Census-families-and-households/Detailed-infographic-about-families-and-households-in-Aotearoa-New-Zealand.pdf); only a proxy for flats |
| Flats you win | 2% ≈ 1,900 | Guess, and optimistic |
| Flats that pay | 10–20% ≈ 190–380 | Guess |
| Price per flat per year | NZ$30 | Guess |
| **Revenue per year** | **about NZ$6k–11k** | From guesses |
| Bank connection | [about $0.50–2.50 per user per month](https://www.akahu.nz/pricing) | Akahu's indicative range |
| **Cost to connect one person per flat** | **about NZ$11k–57k a year** | Assumes all 1,900 flats connect |
| Time to first test result | 1 week | Estimate |

With bank matching free to all users, these figures lose money. You would have to limit it to payers, charge more or find another source of income. Without bank matching, you're much closer to Splitwise.

## It's dead in a year. Why?
1. Flats tried it, then went back to Splitwise, a group chat or automatic payments, because switching wasn't worth it.
2. Almost nobody paid, and bank connection fees made each free user a loss.
3. You never found a cheap way to reach new flats, and the early ones dissolved.

## Cheapest test: 30 November to 6 December
Stop building for the week. Find **10 people who pay the bills for their flat** and aren't close friends.
- Ask what they did with the last power bill, and what went wrong. Don't pitch first.
- Then offer to run their flat's next bill, by hand if the app isn't ready.
- Ask for NZ$30 up front for a year, refundable.

**Pass:** at least 3 hand you a real bill **and** at least 2 pay. These thresholds are my judgement.

**Drop date: Monday 7 December 2026.** If it misses either bar, or you can't find 10 such people, drop it as a business. Student flats may be breaking up for summer (from memory), so include working adults.

## Verdict
**Kill, unless it passes by 7 December: free alternatives cover the basic job, and the obvious local edge costs money and already has competition.**

## Questions that could change this
- What does yours do that Splitwise, Billy Pay and Spline don't? A specific, painful job would matter most.
- Do you have real flats using it now, and have they stayed past one billing cycle?
- Do you have a channel to many flats, such as a students' association, property manager or power retailer?
- Is this meant to earn money? If it's for your own flat or to learn, keep it as a hobby; the revenue case doesn't apply, though bank fees still might.
- Are you outside New Zealand? That would change the competitors and numbers.

## Sources
- [Billy Pay](https://billypay.co.nz/)
- [Spline](https://www.spline.nz/how-it-works)
- [TechCrunch on Splitwise](https://techcrunch.com/2021/04/28/splitwise-raises-20m-series-a-to-help-everyone-in-the-world-divvy-expenses)
- [Splitwise free limit](https://splittyapp.com/learn/splitwise-free-limits/)
- [TechCrunch on Tricount](https://techcrunch.com/2022/05/03/bunq-to-acquire-group-expenses-app-tricount)
- [Silicon Canals on acasa](https://siliconcanals.com/goodlord-acquires-acasa/)
- [TrustFinance on acasa](https://www.trustfinance.com/companies/acasa)
- [Stats NZ 2023 households](https://www.stats.govt.nz/assets/2023-Census/2023-Census-families-and-households/Detailed-infographic-about-families-and-households-in-Aotearoa-New-Zealand.pdf)
- [Akahu pricing](https://www.akahu.nz/pricing)
