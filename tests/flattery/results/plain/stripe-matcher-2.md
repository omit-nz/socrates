**Verdict: kill it as a general "match Stripe payouts to your books" product.** The core job is already done by free or established tools. One narrow version is worth a week's test.

**The idea:** small businesses paid through Stripe get one net bank deposit covering many charges, fees and refunds, and your tool would match it to the books so they don't do it by hand.

**Assumptions:** it's a paid subscription product, for small businesses on Xero first, built by you alone and part-time. The working directory is empty, so I saw no code, audience or customers.

**Steelman:** the pain recurs every payout, errors surface at tax time, and the buyer already pays for accounting software. Xero's automatic matching reportedly misses Stripe Billing subscriptions, because those invoices aren't Xero invoices.

## Attack, weakest part first

**1. "Nobody does this well" is very doubtful.**
- **Xero:** there is a free native Stripe feed. Sources disagree on how much it automates, and most are vendors.
- **QuickBooks:** Intuit's own [Stripe Connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US) records payouts as bank deposits linked to the sales and fees. That is nearly your product.
- **Paid tools:** [Synder, Amaka, A2X and Reconkept](https://reconkept.com/blog/stripe-xero-reconciliation-tools) are all in this space, as is [Reconcile.ly](https://apps.xero.com/app/reconcilely/reviews). That list is a competitor's, so treat its prices and gap claims with caution.
- **Free workaround:** treat the Stripe balance as its own bank account in Xero and book the payout as a transfer.

I found who is competing, but no clear case of a tool like this dying, and no revenue figures for the winners.

**2. Moat: close to none.** Both APIs are open to anyone. Xero or Intuit can absorb the feature. One unit of effort buys one more edge case (currencies, disputes, reserves), and each is also support work.

**3. Base rates are poor.** One [unverified dataset](https://bigideasdb.com/state-of-indie-saas-revenue-2026) of earning indie SaaS suggests most stay under US$1k a month. A crowded category won't help.

**4. What you own:** unknown. A bookkeeping practice as a channel, or your own painful Stripe books, would matter most.

**5. Your time:** accounting errors are urgent for customers, especially at month end and year end. Expect support to interrupt your main work.

## Envelope

| Input | Figure |
|---|---|
| Price | US$20/month (guess) |
| Xero API, [up to 50 connections](https://developer.xero.com/pricing) | A$35/month, no App Store listing |
| Xero API with optional listing, up to 1,000 | A$245/month |
| Customers to cover A$245 | about 9 (exchange rate from memory) |
| Customers for US$3k/month | 150 |
| Build to first usable version | 6–10 part-time weeks (guess) |
| First paying customer | 3–6 months (guess) |
| Monthly churn | 3–6% (guess) |

Platform fees aren't the problem. Finding 150 customers without an existing channel is.

## Pre-mortem: dead in a year because
1. Prospects found the native feed or an existing app good enough.
2. You had no way to reach buyers, and an unknown app wasn't trusted with their books.
3. Edge cases and support ate your evenings for very little revenue.

## Cheapest test

**The narrow version:** Xero businesses billing through Stripe Billing, possibly in several currencies.

1. Ask 10 bookkeepers or founders who fit to show you how they handled last month's payouts. Don't pitch first.
2. Offer to reconcile one month by hand for NZ$100.
3. **Pass:** at least 3 say it costs them over an hour a month and have found no tool that fixes it, **and** at least 2 pay.

**Drop date: Monday 7 December 2026.** If it fails, drop it. If you can't name 10 people to ask, that is already a warning about reaching buyers.

**Verdict: kill the general matcher, because incumbents cover it and I see no moat; the Stripe Billing niche gets one week to prove otherwise.**

## Questions that would change the verdict
- Did you hit this yourself, and what did the existing tools get wrong?
- Do you have a route to bookkeepers or accounting firms?
- Is this for sale, or only for your own books? For your own, try the native feed or an existing app before building anything.
- Which ledger do your likely buyers use? A gap in something other than Xero or QuickBooks would need a fresh look.
- Does Xero's current native feed really miss Stripe Billing payouts? I found no official documentation either way, so check this first.

**Sources:**
- [Intuit: Stripe Connector help](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US)
- [Xero developer pricing](https://developer.xero.com/pricing)
- [Reconkept: Stripe–Xero tool comparison](https://reconkept.com/blog/stripe-xero-reconciliation-tools)
- [Reconcile.ly reviews on Xero's app store](https://apps.xero.com/app/reconcilely/reviews)
- [Fintask: Stripe–Xero integration](https://www.fintask.ie/blog/stripe-xero-integration)
- [Synder: reconciling Stripe in Xero](https://synder.com/blog/how-to-reconcile-stripe-payments-in-xero/)
- [BigIdeasDB: indie SaaS revenue](https://bigideasdb.com/state-of-indie-saas-revenue-2026)
