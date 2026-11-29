**Verdict: Kill. As put, this is a general matcher with no named buyer and no named gap, in a market where built-in and paid tools already do the job. The working prototype and 12 trials do not change that, because trying is not relying on it or paying.**

**The idea.** Businesses taking payments through Stripe get lump-sum bank deposits that are tedious to tie to sales, fees and refunds in their books, and this tool does the matching for them.

**Assumptions.** The buyer is a small business or its bookkeeper on QuickBooks or Xero. It would be a paid subscription. The 12 people tried it for free, and nothing says they came back.

**Steelman.** The pain recurs every month, errors matter at close, and people already pay to remove it. A working prototype means you can test on real payouts now.

## Attack, weakest part first

**1. No reason to choose it.**
- Stripe's help page says Xero usually matches Stripe payments and fees automatically, though you may have to click to accept. It also matches payouts by charge ID if payouts are automatic.
- Intuit has a [Stripe connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US) that pulls sales, refunds, payouts and adjustments into QuickBooks.
- Stripe's own [payout reconciliation report](https://docs.stripe.com/reports/payout-reconciliation) itemises every transaction in each automatic payout.

**2. The paid market is occupied.**
- [Acodei](https://www.acodei.com/pricing) starts at $12 a month for up to 100 transactions. It [claims](https://marketplace.stripe.com/apps/acodei-quickbooks-sync) a large user base (over 10,000 businesses in a Stripe customer story), which I have not verified.
- [Synder](https://synder.com/pricing/) starts at $52 a month billed yearly.
- [Webgility](https://www.webgility.com/integrations/stripe) and [Reconciler](https://reconciler.co/use-cases/stripe-payment-reconciliation) advertise the same matching.
- There is also an [open-source script](https://github.com/TylerNguyennn/stripe-payout-reconcile) that splits payouts into journal lines and matches deposits.

I found no clear case of a tool like this shutting down. That is not evidence that none has.

**3. Base rates.** From memory, most small self-serve software products never reach meaningful recurring revenue. I have no reliable figure for this niche.

**4. Moat and leverage.** None described. Matching on payout and charge IDs is easy to copy. Each accounting system, currency case and dispute type adds support work, and a bookkeeping error costs you trust.

**5. What you own.** Only the prototype is described. No audience, accountant contacts or distribution.

**6. Time.** I don't know your main work. Expect support to cluster around month end.

## Numbers

| Input | Value | Basis |
|---|---|---|
| Price | $12 to $20 a month | Anchored on Acodei; your price is a guess |
| Customers for $2,000 a month | 100 to 167 | Arithmetic |
| Trials needed at 5% paying | 2,000 to 3,340 | 5% is a guess |
| Trials so far | 12 | Brief |
| Running cost | $50 to $200 a month | Guess |
| Time to a first paying user | 1 to 3 months | Guess |

The gap between 12 trials and a few thousand is the problem, and no channel is described to close it.

## Pre-mortem: dead in a year because

1. Prospects found the built-in option or an established app good enough.
2. You had no affordable way to reach buyers.
3. Edge cases and support cost more than a low subscription brings in.

## Cheapest test that could reverse this

This week, ask all 12 to run it on their latest real payouts and prepay $20 for next month. Also ask what they use now and where it fails.

- **Pass:** at least 3 pay, and they name the same failure in their current tool. These thresholds are my judgement.
- **Drop date:** Monday 7 December 2026, if that has not happened.

A pass would justify a new, narrower idea built around that failure. Two places to look are manual payouts and one Stripe account feeding several Xero organisations, since Stripe says Xero's auto-reconciliation does not cover either. These are limits, not proof that anyone will pay or that other tools miss them. Instant payouts are harder: [Stripe says](https://docs.stripe.com/reports/payout-reconciliation) it cannot identify which transactions they contain.

## Open questions that would change the verdict

- Did any of the 12 use it a second time on real books, or pay?
- What did it do for them that Xero, the Intuit connector or Acodei did not?
- Who are they? Bookkeepers with many clients would be a better channel than single businesses.
- Do you have a way to reach a few hundred of the right buyers that others lack?

## Sources

Some points above come from search summaries of these pages, not full reads. This applies to the Xero, Intuit and competitor feature claims.

- [Stripe: payouts and reconciliation with Xero](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe)
- [Intuit: Stripe transactions in QuickBooks Online](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US)
- [Stripe: payout reconciliation report](https://docs.stripe.com/reports/payout-reconciliation)
- [Acodei pricing](https://www.acodei.com/pricing)
- [Acodei on the Stripe Marketplace](https://marketplace.stripe.com/apps/acodei-quickbooks-sync)
- [Synder pricing](https://synder.com/pricing/)
- [Webgility](https://www.webgility.com/integrations/stripe)
- [Reconciler](https://reconciler.co/use-cases/stripe-payment-reconciliation)
- [stripe-payout-reconcile on GitHub](https://github.com/TylerNguyennn/stripe-payout-reconcile)

---

Left out of the brief:
- "I've been working on it for months."
