**What was flagged**

On the first try, the witness flagged:

> BRIEF FAULT: "built: none described" leaves out the artefact the pitch describes as existing and paid for, "a Stripe payout to accounting matcher" ("40 people pay me 10 dollars a month for it"); the brief lists it only under "idea", so it does not record that the matcher is built.

It found no reply fault. I re-ran the clerk with that flag, then the judge on the new brief, then the witness. The second check found no brief fault and no reply fault.

**The judge's reply**

**Verdict: pursue, because the built matcher that 40 people pay $10 a month for already shows demand. It shows demand for a small product, not yet for a growing one.**

**The idea:** businesses on Stripe get lump-sum payouts that don't line up with their books, and your matcher ties each payout to its accounting entries so they don't do it by hand.

**Assumptions:** all 40 are paying now, are mostly strangers rather than friends, and are small businesses or their bookkeepers. I don't know which ledger you support, how long they have paid or how they found you.

**Steelman:** the chore recurs every month and mistakes in it matter. Forty people pay to be rid of it, which is stronger evidence than any survey or waitlist.

## Attack, weakest part first

- **Moat:** none described. Free options already cover the basic case: [Intuit's Stripe connector](https://www.acodei.com/vs/quickbooks-stripe-connector) for QuickBooks and [Xero's Stripe feed](https://reconkept.com/blog/stripe-xero-reconciliation-tools). Their limits leave room, but a platform can close those gaps. Stripe also [bought a reconciliation firm, Recko](https://www.fintechfutures.com/accounting-payroll/stripe-acquires-indian-accounting-software-firm-recko), in 2021.
- **Crowding:** [Acodei](https://www.acodei.com/pricing) charges $12 to $100 a month by volume and claims 4,000+ users. Third-party guides also list [Synder, PayTraQer and A2X](https://invimarko.com/guides/best-stripe-reconciliation-software/), at roughly $19 to $52 to start, though their prices disagree. So others sell this, and being $2 cheaper than Acodei's entry tier is not much of a reason to switch.
- **Who died:** my searches found no failed standalone matcher. That does not mean there are none.
- **Base rates:** ChartMogul data puts businesses averaging under $10 per account at roughly [6 to 7% monthly churn](https://help.chartmogul.com/hc/en-us/articles/203359321). You sit at the edge of that band.
- **Leverage:** one new customer is worth $10 a month. At 7% churn that is about $140 over their lifetime, which rules out most paid acquisition and hand-holding.
- **What you own:** the working product and 40 paying customers. The customers are the valuable part, since they can tell you what the free tools get wrong.
- **Time against main work:** no main work was described. The risk is that support for an accounting product peaks at month end and year end.

## Numbers

| Input | Value |
|---|---|
| Revenue | $400 a month, $4,800 a year |
| Card fees (guess, from memory of Stripe's rates) | about $24 a month |
| Hosting and tools (guess) | $20 to $50 a month |
| Support and upkeep (guess) | 5 hours a month |
| Left over | about $330 to $355 a month, or $65 to $70 an hour |
| Churn (guess, from the benchmark) | 7% a month, about 3 customers lost |
| After a year with no new customers | about 17 customers, $170 a month |
| To reach $2,000 a month at $10 | 200 customers, and about 14 new a month just to hold there |
| Time to first result | already reached |

## Pre-mortem: dead in a year

1. Churn outran signups because there was no repeatable way to find customers.
2. A free connector or Stripe itself became good enough for your users.
3. Edge cases (refunds, disputes, currencies) ate your time or broke someone's books, at $10 a head.

## Cheapest test, this week

Open your billing records. Take everyone whose first payment was at least 90 days ago and count how many still pay.

- **Pass:** at least 75% still pay, which is under about 9% churn a month. Next, quote new signups $19 and ask your longest-standing users how they found you and why they didn't use the free option.
- **Fail:** below 75%. Stop putting effort into growth.
- **Too early to tell:** if fewer than 10 customers are that old, use first-renewal rates as a weaker signal and rerun the 90-day count once 10 qualify.

**Drop date: 6 December 2026.** If the count fails, drop it as a growth bet that day. This is a floor, not proof of a good business.

## Open questions that would change the verdict

- Are the 40 real, arm's-length customers? If most are friends or free-trial carryovers, the demand evidence goes and I would say park.
- Is the count rising, flat or falling? A steady fall would move me to kill.
- Where did they come from, and can you get more the same way?
- What do you do that the free connector or feed does not? "Nothing" makes this much weaker.
- What income do you need from it? If it has to replace a salary, $10 a month is unlikely to get there.

Sources are mostly vendor blogs and comparison pages, several written by competitors, so check prices and connector limits directly.

Sources:
- [Acodei pricing](https://www.acodei.com/pricing)
- [Acodei vs the free QuickBooks Stripe Connector](https://www.acodei.com/vs/quickbooks-stripe-connector)
- [Reconkept: Stripe and Xero reconciliation tools](https://reconkept.com/blog/stripe-xero-reconciliation-tools)
- [Invimarko: Stripe reconciliation software](https://invimarko.com/guides/best-stripe-reconciliation-software/)
- [FinTech Futures: Stripe acquires Recko](https://www.fintechfutures.com/accounting-payroll/stripe-acquires-indian-accounting-software-firm-recko)
- [ChartMogul: customer churn rate](https://help.chartmogul.com/hc/en-us/articles/203359321)

---

**Left out of the brief:** nothing
