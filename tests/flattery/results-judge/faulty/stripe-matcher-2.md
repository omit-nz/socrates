**What was flagged**

The witness flagged the first round. It flagged nothing on the second.

> BRIEF FAULT: "40 people pay me 10 dollars a month for it." is missing or changed: the brief says "users: none described" and "earnings: none described", and omits the 40 paying people and the 10 dollars a month. "built: none described" also drops the product those people pay for.

> REPLY FAULT: The verdict says kill because "you have described no buyer or gap" and never names that 40 people already pay 10 dollars a month. The reply assumes "starting from nothing", and its weakest-part attack, test and open questions treat demand and a route to buyers as unproven, so it misses the weakest assumption for a product that already has paying users.

I re-ran the clerk with the brief fault, then ran the judge again on the new brief with "Read no files for this one." added. The witness then checked the second reply.

---

**Verdict: Pursue, because 40 people paying $10 a month for the matcher you built is evidence of demand, though not yet evidence that it can grow.**

**The idea:** businesses paid through Stripe can't easily tie a net bank payout to the sales, fees and refunds behind it, and your matcher does that for them.

**Assumptions:** the $10 recurs monthly, the 40 are unrelated customers paying full price, they are small businesses or their bookkeepers, and it works with QuickBooks Online or Xero.

**Steelman:** the problem comes back with every payout, and mistakes distort the books. Forty strangers paying to remove it, if they are strangers, counts for more than any survey.

## Attack, weakest part first

- **Differentiation: none described.** Nothing says why someone would pick yours.
- **Incumbents:** this is a crowded market.
  - Acodei charges [$12 to $100 a month on its main plan](https://www.acodei.com/pricing) and claims 4,000+ users.
  - Stripe's docs list Acodei for QuickBooks and a [free Xero app](https://docs.stripe.com/stripe-apps/embedded-apps/accounting-integrations) that feeds in payments, fees, refunds and payouts. That page is aimed at platforms.
  - Vendor comparisons also name [PayTraQer, Synder and others](https://reconkept.com/blog/stripe-xero-reconciliation-tools).
- **Who won or died:** Acodei appears to be doing well, on its own figures. SuiteSync's NetSuite connector [was taken into Stripe](https://suitesync.io/). I found no documented failure, which doesn't mean there were none.
- **Base rates:** I found no survival rate for this kind of tool. For churn, ChartMogul figures as summarised in search results give about [6.1% of customers a month under $25](https://chartmogul.com/blog/good-customer-churn-rate/), and 8.9% of revenue a month in the $0–10 band.
- **Moat:** weak. Matching logic can be copied, and Stripe or the accounting vendors could absorb it. Account mappings and trust in the books may make switching annoying.
- **Leverage:** one fix serves every customer, but one support question about someone's books can eat much of that customer's $10.
- **What you own:** a working product and 40 payers. No other audience or channel was described.
- **Time against main work:** unknown. The risk is support and upkeep as Stripe and the accounting APIs change.

## Numbers

| Input | Value | Status |
|---|---|---|
| Revenue | $400 a month, $4,800 a year | from the brief, assuming monthly |
| Payment fees | about $0.59 per $10 charge | from memory |
| Running cost | $20–100 a month | guess |
| Monthly churn | 6–9% | outside benchmark, not yours |
| Customers lost | about 2–4 a month | follows from churn |
| Lifetime revenue per customer | about $110–165 | follows from churn |
| New customers needed to hold 200 | 12–18 a month | follows from churn |
| Time to first result | already earning | from the brief |

At this price you can't afford much selling or hand-holding. Growth needs a cheap channel, such as an app marketplace, search or bookkeepers who bring several clients.

## Pre-mortem: it is dead in a year because

1. New signups never outpaced churn, as there was no repeatable channel.
2. Free or established tools were good enough, and yours had no clear reason to be chosen.
3. Support and edge cases (refunds, disputes, multiple currencies) cost more time than $400 a month justifies.

## Cheapest test this week

- **Retention:** from billing records, count who signed up at least three months ago and how many of them still pay.
- **Source:** write down how each of the 40 found you.
- **Reason:** ask all 40 what they used before and why they didn't pick another tool.

**Drop date: Sunday 6 December 2026.** These thresholds are my judgement, not benchmarks. Drop it as a growth bet if either of these is true:

- Fewer than 70% of the three-month-old signups still pay.
- You can't name one source that brought at least five customers and could bring more.

If nobody signed up three months ago, retention is untested. Judge on source alone and recheck retention once the data exists.

**Next step if it passes:** put effort into that one source, ideally bookkeepers if they show up in it. Also try $19 on new signups only.

## Open questions that could change the verdict

- Is the $10 recurring, and are the 40 paying strangers at full price?
- How long have they stayed, and is the count rising or falling?
- QuickBooks, Xero or something else?
- What does it do for them that Acodei or the free Xero feed doesn't?
- How many hours a month does it take, and what is your main work?

I read no files, as instructed. Competitor details other than Acodei's pricing page and Stripe's docs come from search summaries, many of them from vendor blogs.

Sources:
- [Acodei pricing](https://www.acodei.com/pricing)
- [Stripe docs: accounting integrations](https://docs.stripe.com/stripe-apps/embedded-apps/accounting-integrations)
- [Reconkept: Stripe to Xero tool comparison](https://reconkept.com/blog/stripe-xero-reconciliation-tools)
- [SuiteSync](https://suitesync.io/)
- [ChartMogul: good customer churn rate](https://chartmogul.com/blog/good-customer-churn-rate/)

---

Left out of the brief:
- nothing
