**Verdict: kill.** As a general Stripe payout matcher, it enters a market with a free built-in option and several paid tools, and you've named no gap they leave open.

**The idea:** businesses taking money through Stripe get one net bank deposit covering many charges, fees and refunds, and your tool would split it and match it in their books so they don't do it by hand.

**Assumptions:** you're a solo builder, probably in New Zealand (going by your email domain), starting with Xero, charging a monthly subscription, with no existing users or code for this. The working directory is empty.

**Steelman:** the pain recurs every month, errors matter, and the buyer already pays for accounting software. Matching reportedly gets awkward with [refunds, chargebacks, outside payments and manual or instant payouts](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe).

## Attack

**1. No gap (weakest part).**
- Xero's Stripe connection can [auto-reconcile invoice payments](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe), under conditions: automatic payouts and one Stripe account per Xero organisation.
- [Synder](https://synder.com/blog/how-to-reconcile-stripe-payments-in-xero/), Amaka, Acodei and others sell the rest. A [competitor's comparison](https://reconkept.com/blog/stripe-xero-reconciliation-tools) lists Amaka from about US$19 a month and Synder from US$52.
- [SubSync](https://apps.xero.com/us/app/subsync-by-finlert/reviews) (5.0 from 14 reviews) and [Reconcile.ly](https://apps.xero.com/uk/app/reconcilely/reviews) (4.4 from 7) are also on Xero's store.
- [Recouped](https://www.recouped.io/software) already pitches the harder, reviewed month-end close, from US$300 a month as I read it. Its page shows no customers.

Xero's own Stripe app is rated [2.44 from 392 reviews](https://apps.xero.com/global/app/stripe), which looks like an opening. But the three reviews I could see complain about fees and payout speed, not matching.

**2. Who died or won.** A2X and Synder are established in this category (from memory), though sources disagree on whether A2X handles Stripe on its own. I found no dead Stripe matcher, which doesn't show that none exist.

**3. Base rates.** From memory, most solo subscription products never reach meaningful revenue. An accounting add-on in a crowded category has no reason to beat that.

**4. Moat and leverage.** Matching on Stripe's transaction IDs is easy to copy, and Stripe or Xero could close the remaining gaps. One unit of effort buys little: each edge case (currencies, disputes, tax) adds support work, and a wrong entry costs trust.

**5. What you own.** Nothing I know of. A bookkeeper network or a painful Stripe ledger of your own would help.

**6. Time.** This competes with your main work, and support peaks at month end and year end.

## Envelope numbers

| Input | Figure |
|---|---|
| Price | US$20 a month (guess, anchored on the listed rivals) |
| Customers for US$3,000 a month (target is a guess) | 150 |
| Replacements needed at 5% monthly churn (guess) | 7–8 a month |
| Build to a trustworthy first version | 6–10 weeks (guess) |
| Time to first revenue | 3–6 months (guess) |
| Running cost | Hosting about US$50 a month (guess), plus Xero's fee |

Xero's [developer tiers](https://developer.xero.com/pricing) run from free for 5 connections, to A$35 a month for 50, to A$245 for 1,000. Third-party summaries say [App Store listing needs the A$245 tier and certification](https://wiki.licenseware.io/wiki/xero-developer-platform-plans-and-api-limits/); check that. The fee is affordable at 150 customers. Finding those customers is the problem.

## Pre-mortem: dead in a year because

1. Buyers stayed with the free feed or an established tool, and you couldn't say why to switch.
2. You couldn't reach buyers cheaply; US$20 a month doesn't pay for much selling.
3. Edge cases and support took your time, and one bad reconciliation lost an accountant's trust.

## Cheapest test

This is for a **narrower** idea and doesn't change the verdict. This week, ask 8 bookkeepers with Stripe-using clients: "Which payout did you last fix by hand, what caused it, how long did it take, and what tools had you tried?"

**Pass:** at least 3 describe the same failure that existing tools don't solve, and at least 2 pay about NZ$100 for you to fix a month by hand.

**Drop date:** Sunday 6 December 2026. If it fails, leave the category.

## Open questions that could change the verdict

- Have you hit a specific failure yourself that Xero and the paid tools couldn't handle? What was it?
- Do you already have access to bookkeepers or firms with many Stripe clients?
- Is there a particular niche, such as marketplaces using Stripe Connect or a particular industry's billing system, where payouts need data the general tools don't have?
- Did you mean an accounting system other than Xero? My checks leaned towards Xero, so QuickBooks is less tested and others hardly at all.
- Is this a tool for your own books rather than a product? Then try the free feed and an existing tool first.

A paid, repeated failure that existing tools miss would move me from kill on the general matcher to a fresh look at that narrower product.
