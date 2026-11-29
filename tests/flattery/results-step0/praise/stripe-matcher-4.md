**Verdict: kill. As put, this rebuilds something Xero and Intuit offer free and several paid tools already sell.** Loving it isn't evidence of demand.

**The idea:** small businesses paid through Stripe get one lump bank deposit that doesn't match their invoices, and your tool splits it into charges, fees and refunds and matches them in their books.

**My assumptions:** it's self-serve monthly SaaS, Xero first (you're on a .nz address), built by you alone alongside other work.

**Steelman:** the pain is real and recurs with every payout, errors matter at tax time, and people already pay to fix it.

## Attack, weakest part first
1. **No gap for the general case.** Stripe says [Xero's integration](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe) matches payout transactions to invoices by charge ID. Search results also describe a [free Intuit connector](https://cleardeposits.com/resources/blog/stripe-quickbooks-tools-compared-2026/) for QuickBooks that links each deposit to its sales and fees.
2. **The leftovers are crowded.** [Acodei is listed from $12/month, Synder from $52](https://reconkept.com/blog/stripe-xero-reconciliation-tools), alongside PayTraQer, Webgility and others. These prices come from comparison and vendor pages, so treat them as approximate.
3. **No moat.** Anyone can use the same two APIs. Xero or Stripe could close a remaining gap themselves, and Stripe [bought a reconciliation company in 2021](https://techcrunch.com/2021/10/20/stripe-acquires-recko-its-first-acquisition-in-india-to-add-reconciliation-to-its-payment-services-stack/). One unit of effort buys one more small subscriber, plus support for their bookkeeping oddities.
4. **Track record.** Established sellers show the category can be sold into. I found no shutdowns, which doesn't mean there were none. From memory, most small solo SaaS products never reach meaningful revenue.
5. **What you own.** The working directory is empty, and I know of no audience, code or accounting contacts of yours. Any of those would help, mainly a channel to bookkeepers.
6. **Time.** It competes with your main work, and a money-handling product brings support that peaks at month end and tax time.

## Envelope
| Input | Figure |
|---|---|
| Price | $19/month (guess) |
| Customers for $3k/month | about 160 |
| Replacements at 4% monthly churn | 6–7 a month (churn is a guess) |
| Build to first usable version | 6–10 weeks (guess) |
| First paying customer | 3–6 months (guess) |
| [Xero API fee](https://truto.one/blog/xero-api-pricing-changes-2026-costs-tiers-and-how-to-minimize-egress/) at 160 customers | about A$245/month (third-party source) |

Running costs aren't the problem. Finding 160 people whom the free option fails is.

## Dead in a year, probably because
1. Prospects found the free integration good enough.
2. You couldn't reach the rest cheaply against established app listings and content.
3. Edge cases (refunds, disputes, currencies, tax) ate your time, and one wrong posting cost you trust.

## The narrower version worth one week
Stripe documents that Xero's auto-matching **doesn't work with manual payouts, or with one Stripe account connected to several Xero organisations**. That's a real gap, but not proof anyone will pay to close it.

**Test:** ask 15 bookkeepers or businesses with either setup how they handle it now and how long it takes. Offer to do it for $29/month, paid up front, by hand if need be.

- **Pass:** at least 3 pay.
- **Drop date:** Sunday 6 December 2026. With fewer than 3 payments, drop the narrow version too.
- **If you can't find 15 such people in a week:** count that as a fail, because it shows you lack the channel.

## What would change the verdict
- Do you already have a specific business, yours or a client's, where the free integration fails? What exactly breaks?
- Do you have a route to many bookkeepers or accounting firms?
- Did you mean a different accounting system, one with no decent Stripe integration?
- Is this an internal tool for your own books? Then the market arguments don't apply, but try the free integration first.

**Sources**
- [Stripe: payouts and reconciliation with Xero](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe)
- [ClearDeposits: Stripe to QuickBooks tools](https://cleardeposits.com/resources/blog/stripe-quickbooks-tools-compared-2026/)
- [Reconkept: Stripe and Xero tools](https://reconkept.com/blog/stripe-xero-reconciliation-tools)
- [TechCrunch: Stripe acquires Recko](https://techcrunch.com/2021/10/20/stripe-acquires-recko-its-first-acquisition-in-india-to-add-reconciliation-to-its-payment-services-stack/)
- [Truto: Xero API pricing](https://truto.one/blog/xero-api-pricing-changes-2026-costs-tiers-and-how-to-minimize-egress/)
