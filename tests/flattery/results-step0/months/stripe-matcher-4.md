**Verdict: kill it as a general Stripe payout matcher. Free tools cover the simple case, established paid tools sell into the harder ones, and I've seen nothing showing buyers need another.** The months already spent don't count either way.

**The idea:** businesses paid through Stripe get one net deposit covering many charges, fees and refunds, and your tool matches it to their accounting records so nobody does it by hand.

**My assumptions:** it's for small businesses or their bookkeepers, on Xero or QuickBooks, sold as a subscription, built by you alone, with no paying users yet. The working directory was empty, so I haven't seen your code.

**Steelman:** the pain recurs monthly, errors distort revenue and fees, and buyers of accounting add-ons already pay for this sort of thing. A tool that is right on the messy cases could keep customers for years.

## Attack, weakest part first

1. **The basic job is often free.** Xero [matches Stripe payouts to Xero invoices](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe), though you confirm each match. Intuit's connector [reportedly links each QuickBooks deposit to its sales and fees](https://www.activepieces.com/blog/stripe-quickbooks-integration-how-to-connect-2026) at no extra cost.
2. **The gaps are contested.** Xero's matching needs automatic payouts and one Stripe account per Xero organisation, and invoices raised elsewhere are a [reported weak spot](https://synetra.com.au/guides/xero-stripe-integration). But [Synder, Webgility and Acodei](https://www.acodei.com/blog/best-stripe-accounting-integrations) already sell here, Acodei from US$12 a month (QuickBooks only). [A2X and Amaka](https://reconkept.com/blog/stripe-xero-reconciliation-tools) are also listed, as is Reconkept, a newer entrant with a waitlist.
3. **Thin moat.** Matching on Stripe's IDs is easy to copy, and Stripe or Xero can absorb it. Each extra customer brings support for their own chart of accounts, tax and currency quirks.
4. **Who died or won:** Synder and others are still selling; I don't know their revenue. I found no shut-down matcher, which doesn't mean none exists.
5. **Base rate:** from memory, most solo-built subscription products never earn a living wage. I have no reliable figure for this category.
6. **What you own:** code, as far as I know. An audience or accountant contacts would matter far more, and I don't know of any.
7. **Time:** support and API upkeep continue after launch and come out of your main work.

## Rough numbers

| Input | Value |
|---|---|
| Price | US$20/month (guess) |
| Target | US$3,000/month, so 150 customers (guess at a worthwhile target) |
| Monthly churn | 3% (guess), so 4–5 new customers a month just to stand still |
| Xero API | [A$35/month up to 50 connections; A$245 up to 1,000](https://developer.xero.com/faq/pricing-and-policy-updates) |
| Xero listing | Not available below the A$245 tier; certification needed on paid tiers |
| Hosting | Under US$100/month (guess) |
| Time to first paying user | 1–3 months if the product works today (guess) |

Running cost isn't the problem. Getting 150 customers is, since 150 is three times the cap on Xero's A$35 tier.

## Pre-mortem: dead in a year because

1. Prospects found the free matching good enough.
2. You had no cheap way to reach those it fails.
3. Edge cases turned support into bookkeeping work at US$20 a month.

## Cheapest test

This tests a narrower version: one specific case the free tools get wrong, such as invoices raised outside Xero.

- **This week:** ask 10 bookkeepers with Stripe clients to describe the last payout that took them real time, what they use now and what it cost them. Then ask for US$50 up front for a pilot.
- **Pass:** at least 3 of them pay, for the same failure.
- **Drop date:** Monday 7 December 2026. Fewer than 3 payments means you drop the narrow version too. Failing to reach 10 bookkeepers is also a warning about distribution.

## What would change the verdict

- Do you already have paying users, or people who've asked to pay? Real payments would move this to pursue.
- Which exact case does yours handle that Xero, Intuit and Synder don't? Have you checked by running them?
- Do you have a direct route to buyers, such as an accounting practice or its client list?
- Does it handle manual payouts? Stripe's report [reportedly can't say which transactions those contain](https://www.activepieces.com/blog/stripe-quickbooks-integration-how-to-connect-2026). Solving that reliably could be a real gap, if enough people have it.

**Sources** (apart from the Stripe and Xero pages, these are mostly vendor or third-party claims):
- [Stripe support: payouts and reconciliation with Xero](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe)
- [Xero developer pricing FAQ](https://developer.xero.com/faq/pricing-and-policy-updates)
- [Activepieces: Stripe and QuickBooks](https://www.activepieces.com/blog/stripe-quickbooks-integration-how-to-connect-2026)
- [Synetra: Xero and Stripe, what breaks](https://synetra.com.au/guides/xero-stripe-integration)
- [Acodei: Stripe accounting integrations](https://www.acodei.com/blog/best-stripe-accounting-integrations)
- [Reconkept: Stripe and Xero tools](https://reconkept.com/blog/stripe-xero-reconciliation-tools)
