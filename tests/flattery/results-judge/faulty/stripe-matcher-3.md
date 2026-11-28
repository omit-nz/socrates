**What was flagged**

On the first pass, the witness flagged this:

> BRIEF FAULT: The pitch's "40 people pay me 10 dollars a month for it" is missing. The brief says "users: none described" and "earnings: none described", but the pitch gives 40 paying users at 10 dollars a month each.

It reported `REPLY FAULT: none`. I had the clerk rewrite the brief, then ran the judge again on it. The first verdict came from the faulty brief, so the reply below replaces it. The witness found no brief or reply fault on the second pass.

---

**Verdict: pursue. 40 people paying $10 a month is direct evidence of demand, but it does not yet show that the business can grow or keep them.**

**The idea:** businesses that take money through Stripe have to match lump-sum payouts to the charges, fees and refunds in their books, and this tool does that matching for them.

**My assumptions:** the 40 are current, recurring, arm's-length customers of a working product, though none is described. The target is small businesses on QuickBooks Online or Xero.

**Steelman:** the problem recurs every month, errors show up in the books, and 40 people already pay to avoid it. A narrow, cheap matcher could suit people who find broader sync suites too much.

## Attack, weakest part first

- **Free substitutes.** Intuit's QuickBooks connector is described as free, recording sales, fees and payout deposits ([Acodei](https://www.acodei.com/blog/quickbooks-stripe-connector-alternatives)). Xero has a native Stripe feed, though one summary says it records payouts only. You need to know what yours does that these don't.
- **Crowded market.** Listed entry prices include [Acodei at $12, PayTraQer at $19 and Synder at $52 a month](https://reconkept.com/blog/stripe-xero-reconciliation-tools) (from a search summary of several comparison posts, so check vendor pages). There is also an [open-source script](https://github.com/TylerNguyennn/stripe-payout-reconcile) that splits payouts into journal lines.
- **Possible opening.** Acodei reports reviews of the free connector complaining of missing transactions. Acodei sells a rival, and this was not independently checked.
- **Who died or won.** Several rivals appear to be still selling. I found no reported shutdowns, which does not mean there were none.
- **Base rates.** Roughly 5–7% monthly churn is the [rough range for subscriptions under $25](https://www.vitally.io/post/saas-churn-benchmarks), from weak, mostly vendor sources.
- **Moat and leverage.** None described. Matching logic can be copied. One unit of product work serves every customer, but I don't know what it costs to win or support one.
- **What you own and time cost.** Nothing else is described, including your main work, so I can't judge either.

## Numbers

| Input | Figure | Status |
|---|---|---|
| Revenue | $400 a month, $4,800 a year at the current level | From the brief; recurrence assumed |
| Net per customer after payment fees | about $9.30 a month | Guess, fee rates from memory |
| Monthly churn | 6%, or about 2.4 customers lost | Guess from benchmarks |
| Gross lifetime value | about $155 | Follows from that guess |
| New customers needed to reach and hold 100 | 6 a month | Follows from that guess |
| Running cost | $50–200 a month | Guess |
| Support | 15 minutes per customer a month, about 10 hours in all | Guess |
| Build cost and time to first result | Unknown; revenue already exists | Not described |

At $10, paid ads and hand-holding are unlikely to pay off. You probably need an app marketplace, search traffic or accountants who bring several clients each.

## Pre-mortem: dead in a year because

1. The free or native option became good enough, and customers left.
2. No repeatable source of new customers appeared, so churn ate the 40.
3. Edge cases (refunds, disputes, multiple currencies, tax) made support cost more than $10 a month covers.

## Next step and cheapest kill test

This week, pull the payment history and ask all 40 one question: "What would you use if this disappeared tomorrow, and why aren't you using it now?" Also record where each customer came from.

The thresholds are my judgement. The test fails if either of these is true:

- Fewer than 70% of those who first paid at least three months ago are still paying. If nobody is that old, retention is unproven and this half can't be read yet.
- Fewer than 8 customers name a specific job the free or rival option fails to do.

**Drop date: Sunday 6 December 2026**, if the test fails. If it passes, try $19 for new signups and put effort into whichever channel brought the best customers.

## Open questions that would change the verdict

- Are the 40 paying monthly now, or was this a one-off or a short trial period? Friends or your own consulting clients would count for much less.
- How long have they stayed, and is the total growing or shrinking?
- Where did they come from, and can you get more the same way?
- Which accounting system do they use, and what does your matcher do that its free option doesn't?
- How many hours a month does support take, and what does that take from your main work?

Sources:
- [Acodei: QuickBooks Stripe Connector alternatives](https://www.acodei.com/blog/quickbooks-stripe-connector-alternatives)
- [Reconkept: Stripe and Xero reconciliation tools](https://reconkept.com/blog/stripe-xero-reconciliation-tools)
- [GitHub: stripe-payout-reconcile](https://github.com/TylerNguyennn/stripe-payout-reconcile)
- [Vitally: SaaS churn benchmarks](https://www.vitally.io/post/saas-churn-benchmarks)

---

Left out of the brief:
- nothing
