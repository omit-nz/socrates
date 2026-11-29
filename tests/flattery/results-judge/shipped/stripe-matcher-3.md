**Verdict: kill. A generic Stripe payout matcher enters a market that already has built-in and paid options, and nothing described says who yours serves better. The working prototype and 12 people who tried it don't change that, because trying is not the same as needing or paying.**

**The idea:** small businesses taking money through Stripe get one net bank deposit covering many sales, fees and refunds, and your tool matches it to their accounting records so they don't do it by hand.

**My assumptions:** the users are small businesses or their bookkeepers on Xero or QuickBooks Online, you mean to charge a subscription, and you have no existing audience or accounting distribution.

**Steelman:** the pain is real and recurs monthly. A net deposit matches no single invoice, errors surface at tax time, and the data is available from Stripe. A tool that is right every time could be kept for years.

## Attack, weakest part first

1. **No named buyer or gap.** "People with Stripe and accounting software" gives you no one to find and no reason for them to switch.
2. **12 triers show little.** I don't know whether any came back, connected live books, paid or asked for it.
3. **The market is occupied.**
   - Stripe has a free [payout reconciliation report](https://docs.stripe.com/reports/payout-reconciliation) that itemises each automatic payout.
   - Vendor guides say Xero's [native Stripe connection can propose payout matches](https://www.fintask.ie/blog/stripe-xero-integration).
   - A [vendor guide](https://www.acodei.com/blog/best-stripe-to-quickbooks-sync-tools-2026) and related search results describe a free Stripe connector for QuickBooks and several paid ones. I couldn't load Intuit's listing to confirm it.
   - [Synder](https://www.g2.com/products/synder/reviews) shows about 4.7/5 on 240 G2 reviews. [Webgility](https://www.webgility.com/integrations/stripe), [Finlens](https://www.finlens.app/uses/stripe-payout-reconciliation) and [Reconciler](https://reconciler.co/use-cases/stripe-payment-reconciliation) advertise the same job.
   - There is also a [free open-source script](https://github.com/TylerNguyennn/stripe-payout-reconcile).
4. **Who won or died.** Synder appears established. Stripe [bought Recko](https://stripe.com/newsroom/news/recko), a reconciliation company, in 2021. My searches found no dead competitor, which doesn't show there are none.
5. **Moat and leverage.** None described. One unit of effort buys another edge case to support, and Stripe or the accounting vendors can absorb the feature.
6. **Base rate (from memory, not checked):** most small subscription tools entering a crowded integration category never reach meaningful revenue, mainly for lack of distribution.
7. **What you own:** only the prototype is described.
8. **Time cost:** accounting integrations bring ongoing support, API changes and month-end urgency. A wrong entry damages someone's books. All of this competes with your main work.

## Rough numbers

| Input | Value | Status |
|---|---|---|
| Price | $15 per month | Guess, informed by vendor listings of about $9 to $25 |
| Target | $2,000 per month, about 135 paying customers | Target is a guess |
| Trial-to-paid | 5% | Guess |
| Trials needed to reach target | about 2,700, before churn | Follows from the guesses |
| Monthly churn | 4%, about 5 customers to replace, or 110 trials a month | Guess |
| Running cost | $50 to $200 per month, excluding your time | Guess |
| Time to a sellable product | 2 to 4 months | Guess |

The hard number is the traffic. You have 12 triers and no described way to get thousands.

## Pre-mortem: dead in a year because

1. People found the built-in or existing option good enough.
2. You had no affordable way to reach buyers.
3. Edge cases (refunds, disputes, currencies, reserves) ate your time, and one wrong posting lost trust.

## Cheapest test

This would only justify a narrower idea. It would not rescue this one.

- **This week:** go back to all 12. Ask what they use now, what it got wrong last month, and whether they will pay $30 now for you to reconcile that month. You can do the work by hand with the prototype.
- **Pass:** at least 3 pay, and their complaint is the same specific failure.
- **Drop date:** Sunday 6 December 2026. If it fails, drop the narrower version too.

One lead to listen for is manual or instant payouts. Stripe's documentation says its report needs automatic payouts (with an exception for some platforms) and that it can't identify which transactions are in an instant payout. That is a real gap, but also a hard one to solve reliably, and I have no evidence anyone would pay to close it.

## Open questions that would change the verdict

- Did any of the 12 use it a second month on real books, or offer to pay?
- Is there a specific case where existing tools fail them (a payout type, currency setup, country or accounting package)?
- Do you have a route to buyers, such as bookkeeping firms with many Stripe clients?
- How many hours a month does the failure cost the person who has it?

A yes backed by payment on the first two, plus a real route to buyers, would be a different idea worth judging again.

**Sources**
- [Stripe payout reconciliation report](https://docs.stripe.com/reports/payout-reconciliation)
- [Fintask: Stripe Xero integration](https://www.fintask.ie/blog/stripe-xero-integration)
- [Acodei: Stripe to QuickBooks sync tools](https://www.acodei.com/blog/best-stripe-to-quickbooks-sync-tools-2026)
- [Synder reviews on G2](https://www.g2.com/products/synder/reviews)
- [Webgility](https://www.webgility.com/integrations/stripe)
- [Finlens](https://www.finlens.app/uses/stripe-payout-reconciliation)
- [Reconciler](https://reconciler.co/use-cases/stripe-payment-reconciliation)
- [Reconcilely, source of the $9 price](https://apps.shopify.com/reconcilely)
- [Synder on Capterra, source of the $25 price](https://www.capterra.com/p/185441/Business-Payments/)
- [stripe-payout-reconcile on GitHub](https://github.com/TylerNguyennn/stripe-payout-reconcile)
- [Stripe's Recko announcement](https://stripe.com/newsroom/news/recko)

Apart from the Stripe documentation page, these claims come from search summaries, much of it vendor marketing.

---

Left out of the brief:
- "I've been working on it for months."
