**What was flagged**

First check:
> BRIEF FAULT: The pitch's "40 people pay me 10 dollars a month for it." is missing; the brief says "users: none described" and "earnings: none described".

> REPLY FAULT: The verdict "kill. As put, this is a general matcher with no described buyer" and the attack "No buyer" miss that 40 people pay 10 dollars a month. The verdict line also does not name that paying base or revenue, and the attack missed the weakest assumption of an idea that already has paying users, treating demand and a buyer as absent.

I reran the clerk with the brief fault, then ran the judge again on the new brief, with "Read no files for this one." added.

Second check:
> BRIEF FAULT: "built: none described" leaves out the described artefact: the pitch's "a Stripe payout to accounting matcher" exists and is in paid use ("40 people pay me 10 dollars a month for it"), yet it appears only as "idea" and not as something built.

> REPLY FAULT: none

Nothing was run again after this, as only one second try is allowed. The reply below was therefore judged on a brief that still carries that flagged fault.

---

**Verdict: pursue. 40 people paying $10 a month is evidence of demand, but it shows a small business so far, not a growing or defensible one.**

**The idea:** businesses that take money through Stripe can't easily tie each lump payout to the sales, fees and refunds in their books, and a matcher does that for them.

**Assumptions:** the 40 are paying now, monthly, for this matcher. They are small businesses on QuickBooks or Xero, and you run it with little or no team.

**Steelman:** the job recurs every month, mistakes show up at tax time, and 40 people already pay to have it handled. A narrow, cheap tool can suit people who find broad sync suites too much.

## Attack, weakest first

**1. Nothing shows why anyone picks yours.** No problem owner, competitor or advantage was described, and the field is busy. These prices come mostly from vendor and third-party blogs, so check them:
- [PayTraQer from $19 a month and Acodei from $12](https://www.finlens.app/blogs/stripe-payout-reconciliation-tools-accountants-founders).
- Synder from roughly $48 and up, and [Reconciler from $49](https://reconciler.co/use-cases/stripe-payment-reconciliation).
- [Xero's own Stripe feed is free](https://www.2vautomation.ai/blog/stripe-xero-integration/), though it works mainly at payout level. Stripe also has a free payout reconciliation report.
- There is even an [open-source script](https://github.com/TylerNguyennn/stripe-payout-reconcile) for the core split.

**2. The platforms can absorb it.** Stripe bought [Recko](https://stripe.com/newsroom/news/recko), a reconciliation company, and [SuiteSync](https://suitesync.io/), a NetSuite connector. A free feature that is good enough would hit the cheapest paid tools first.

**3. Moat and leverage are thin.** Matching logic can be copied. What might hold users is trust, setup already done and handling of awkward cases (multiple currencies, disputes, negative payouts). I don't know that you have any of these. Each new customer is repeat revenue, but only $10 of it.

**4. Who won or died:** several tools above are still selling. My search found no shutdowns, which does not mean there were none.

**What you own and time cost:** nothing beyond the 40 payers was described. Your main work wasn't described either, so I can't price the conflict. Month-end support is the likely drain (my guess).

## Numbers

| Item | Figure | Status |
|---|---|---|
| Revenue | $400 a month, $4,800 a year | from the brief, assuming monthly billing |
| After card fees | about $376 a month | fee rate from memory |
| Running cost | $20–100 a month | guess |
| Monthly customer churn | about 6% | [ChartMogul median under $25 per account](https://chartmogul.com/blog/good-customer-churn-rate/), not specific to this product |
| Left after a year with no new signups | about 19 of 40 | calculated from that churn |
| New customers needed to stay at 40 | 2 to 3 a month | calculated |
| Customers needed for $5,000 a month | 500 | calculated |
| Time to first result | already earning | from the brief |

Lifetime revenue per customer is about $160 at that churn. That rules out paid sales and most paid ads. From memory, most small subscription products stay small, though 40 payers puts you past the point where many stall.

## Pre-mortem: dead in a year because
1. Signups never became repeatable, and churn halved the base.
2. Support and edge cases cost more time than $400 a month justifies.
3. Stripe, Xero, QuickBooks or a cheap rival covered the job well enough.

## Next step and kill test
Ask all 40 this week to prepay a year of the current service for $100. In the same message, ask what they would use if it disappeared and how they found it.

- **Pass:** at least 8 prepay, and at least 5 name a specific thing the free or rival options fail to do.
- **Fail:** drop it as a growth bet on **2026-12-13**. Stop investing in it; whether to keep serving the payers is a separate call.

Send it by 2026-12-02 so they have time to reply. The thresholds are my judgement, not a benchmark.

If it passes, test $19 a month on new signups and put your effort into the one channel that brought in the most of the 40.

## Open questions that would change the verdict
- **Are the 40 still paying after three or more months?** Heavy early cancellation would move me to park.
- **Are they real strangers at full price?** Friends, one-off payments or heavy discounts would weaken the demand evidence that decides this verdict.
- **Where did they come from?** If it can't be repeated, this is a side income with a ceiling.
- **What do they get that the free feed and $12–19 tools don't?** A clear answer makes the case much stronger.
- **What income do you need from it?** If $400 a month with slow growth isn't worth your time, the answer for you could differ even though demand exists.

**Other sources:** [Stripe's accounting integrations docs](https://docs.stripe.com/stripe-apps/accounting-software-integrations) and [Paddle's churn benchmarks](https://www.paddle.com/blog/average-revenue-churn-rate-benchmarks).

I read no files, as instructed.

---

Left out of the brief:
- nothing
