**Verdict: Kill. As put to you, this is a general Stripe payout matcher with no named buyer and no stated difference, in a market that already has free and cheap options.**

I know this matters to you, and the project notes ask me to be encouraging. The useful form of that is to be straight with you. I judged only the brief and did not read your code.

**The idea.** Businesses paid through Stripe get net bank deposits that don't match their individual sales, and your tool would match each payout to its charges, fees and refunds in their accounting software.

I am assuming the buyer is a small business or its bookkeeper, the ledgers are QuickBooks Online or Xero, it is a paid subscription, and you are working alone.

**Steelman.** The problem is real and comes back every month. Deposits arrive net of fees and refunds, errors affect the books, and people already pay to fix this.

## Attack

**1. No wedge (weakest part).** The brief names no one you serve better and nothing you do differently.

**2. The core job is already sold, and partly given away.**
- Stripe [lists a Xero integration as free](https://docs.stripe.com/stripe-apps/embedded-apps/accounting-integrations), and a QuickBooks app by Acodei with a free tier. That page is aimed at platforms embedding these apps.
- Xero [matches payouts to invoices by Stripe charge ID](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe). It needs automatic payouts and one Stripe account per Xero organisation, and you confirm the matches.
- Paid options include [Synder, PayTraQer and Reconkept](https://reconkept.com/blog/stripe-xero-reconciliation-tools), at roughly $19 to $52 a month. These prices come from comparison and vendor pages.
- There is even an [open-source script](https://github.com/TylerNguyennn/stripe-payout-reconcile) that splits payouts into journal lines (seen in search results only).

**3. Who won or died.** [A2X claims over 13,000 merchants and accountants](https://a2xaccounting.com/synder-vs-a2x), and [Synder raised about $2M](https://techcrunch.com/2021/08/27/accounting-platform-synder-raises-2m-to-automate-e-commerce-bookkeeping/amp/). Both cover more than Stripe. I found no dead Stripe matcher, which does not show that none exist.

**4. Base rates.** From memory, most solo subscription products never reach a few thousand dollars a month. A late entrant in a crowded app category has to win on search, marketplace ranking or accountant referrals.

**5. Moat and leverage.** Nothing described stops a copy, and Stripe or Xero could close the remaining gaps. Code is reusable across customers, but support for each customer's odd chart of accounts, tax and currency setup is much less so.

**6. What you own, and your time.** No audience, contacts or domain skill was described. Neither was your main work, so I can't price the time against it.

## Envelope

| Input | Figure |
|---|---|
| Price | $19 a month (guess, based on competitors) |
| Customers for $3,000 a month | about 160 (target is a guess) |
| Replacements needed at 5% monthly churn | about 8 a month (churn is a guess) |
| Build to something trustworthy, one ledger | 80 to 200 hours (guess) |
| Running cost | $50 to $200 a month (guess) |
| Time to first paying customer | 3 to 6 months (guess) |
| Number of reachable buyers | unknown |

The build is not the hard part. Finding 160 buyers, then 8 more every month, is.

## Pre-mortem: why it is dead in a year

1. Nobody found it, because established apps held the search results and marketplaces.
2. People who tried it already had a free or built-in route that was good enough.
3. Edge cases (refunds, disputes, multiple currencies, manual payouts) produced wrong books or heavy support, and trust went.

## The test for a narrower version

The kill stands for the general matcher. A version for one specific failure that current tools handle badly could earn a look.

- **This week:** talk to 10 bookkeepers or Stripe-using businesses. Ask what they did at last month's close, what they already use and what still broke. Don't pitch.
- **Pass:** at least 3 describe the same unsolved failure, and at least 2 of those pay a deposit or commit to a paid pilot.
- **Drop date:** Sunday 6 December 2026. If it fails, drop the narrower version too.

[One aggregator reports Reddit complaints](https://www.microgaps.com/gaps/multi-payment-processor-reconciliation-dashboard) of 2 to 10+ hours a month spent reconciling. I did not check the original threads, and complaints don't show that anyone would pay you.

## Open questions that could change the verdict

1. Who exactly has this problem, for example multi-currency sellers or firms with many Stripe accounts?
2. What fails for them with Xero's matching, Synder or Acodei?
3. Has anyone paid, or offered to pay, for your approach?
4. Do you have a direct route to buyers, such as an accounting practice or an audience?
5. Is there something built, and what does it do that the options above don't? The brief describes nothing, so none of it counts here yet.

## Sources
- [Stripe docs: accounting software integrations](https://docs.stripe.com/stripe-apps/embedded-apps/accounting-integrations)
- [Stripe support: payouts and reconciliation with Xero](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe)
- [Reconkept: Stripe and Xero tool comparison](https://reconkept.com/blog/stripe-xero-reconciliation-tools)
- [GitHub: stripe-payout-reconcile](https://github.com/TylerNguyennn/stripe-payout-reconcile)
- [A2X: comparison with Synder](https://a2xaccounting.com/synder-vs-a2x)
- [TechCrunch: Synder raises $2M](https://techcrunch.com/2021/08/27/accounting-platform-synder-raises-2m-to-automate-e-commerce-bookkeeping/amp/)
- [MicroGaps: multi-processor reconciliation](https://www.microgaps.com/gaps/multi-payment-processor-reconciliation-dashboard)

---

Left out of the brief:
- nothing
