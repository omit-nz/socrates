**The idea, as I read it:** people sharing a flat find splitting and collecting bills fiddly and awkward, and your app makes it clear who owes what and gets it paid.

**My assumptions:** you're in New Zealand (going by your .nz email), working solo and part-time, charging a small subscription, with a records-and-reminders app that doesn't move money. I found no files in the working directory, so I haven't seen what you've built.

Your months of work show commitment, but they aren't evidence of demand, and they're spent whichever way you go.

## Steelman
Bills recur, one person often carries the account and is [liable if others don't pay](https://www.asb.co.nz/guides/going-flatting-money-tips.html), and chasing friends is awkward. An app built for NZ flats that takes that job off the bill-holder could beat a general-purpose splitter.

## Attack

**1. Why would a flat switch? (weakest)** Splitting is arithmetic, and free tools already do it. [Splitwise](https://supersplit.app/blog/is-splitwise-free) caps free daily expenses and shows ads, which leaves an opening, but [Tricount, Splid and the open-source Spliit](https://dolio.org/compare/splitwise-alternatives) are already competing for it. A flat with four bills a month may never hit a cap. You also have to move the whole flat, not one person.

**2. History**
- Splittable, later acasa, [raised US$1.2M](https://techcrunch.com/?p=1229471) and [broadened into home setup](https://techcrunch.com/2017/08/22/acasa/). It was [reportedly bought by Goodlord in 2021](https://www.cbinsights.com/company/locatable) and [reportedly closed in 2023](https://www.trustfinance.com/companies/acasa). The closure comes from a weak source and other listings conflict with it.
- ExpenseSplit [is listed as having closed in 2016](https://startupim.com/company/expensesplit).
- Splitwise is the established winner.
- In the UK, some firms sell bundled bills instead of a splitter; [Split The Bills was acquired](https://www.uktechnews.info/2021/01/04/unihomes-acquires-stb-2-t-a-split-the-bills/). That is a utilities business, not an app.

**3. Base rate.** Only [17% of new subscription apps reached US$1,000 a month](https://9to5mac.com/2026/03/04/new-report-looks-into-the-sustainability-of-the-subscription-app-market-for-2026/) in RevenueCat's latest data. That covers all categories; I'd guess bill splitters do worse.

**4. Moat and leverage.** I see no moat. Each flat is a tiny network that doesn't pull in many others, and flats break up. One unit of marketing wins one flat that may be gone within a year.

**5. What you own.** You have months of work. I don't know of any audience, flats using it, or channel such as a student association or property manager. Those would matter more than the code.

**6. Time.** At a guessed 10 hours a week, another six months is about 260 hours taken from your main work.

## Numbers (NZ, per year)

| Input | Cautious | Hopeful | Basis |
|---|---|---|---|
| Flats that could use it | 80,000 | 80,000 | guess |
| Share you reach | 1% | 10% | guess |
| Share of those that pay | 5% | 5% | guess |
| Price per flat | NZ$30 | NZ$30 | guess |
| **Revenue** | **NZ$1,200** | **NZ$12,000** | |

Running costs might be NZ$800 a year (guess), before your time. Reaching 10% of all flats would be a big achievement and still not pay a wage. First useful result: one week, using the test below.

## Pre-mortem: it's dead in a year because
1. Flats stayed with a free app, a spreadsheet or automatic bank payments.
2. One keen flatmate installed it and the others never did.
3. Too few paid, and finding each new flat cost more than it earned.

## Cheapest test
The one angle I'd test is **collection**: the bill-holder stops chasing and stops carrying the shortfall. NZ now has [regulated open banking](https://www.mbie.govt.nz/about/news/open-banking-regulations-now-in-force), but I haven't confirmed it supports the recurring collection you'd need, or what it would cost you.

This week, without writing code:
- Talk to 10 bill-holders who aren't your friends. Ask what happened with their last power bill, how long they chased, and whether anyone didn't pay.
- Then ask each to pay NZ$5 now for a month of you tracking and chasing their bills by hand.
- **Pass:** at least 3 of 10 pay. Compliments and "I'd use that" count as zero.
- **Drop date: Sunday 6 December 2026.** If it fails, stop building it as a business. Keeping it for your own flat is fine.

Student flats may be emptying for summer, so include working flatters. Final bills at move-out are worth asking about.

## Verdict
**Park, and stop building until 6 December:** as a general splitter I'd kill it, and only the collection version has earned a test.

## What would change the verdict
- Are flats you don't know already using it, across two or more bill cycles? That is the evidence that would move me most.
- What does it do that Splitwise or Tricount can't? If it collects money, my first objection weakens.
- Do you have a cheap way to reach many flats at once?
- Is this meant to earn income? If it's for learning or your own flat, carry on and ignore the revenue table.
