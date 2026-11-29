You love it; I don't yet. As a general product I'd kill it.

**The idea:** businesses paid through Stripe get lump-sum bank deposits that don't match their invoices, and your tool splits each payout into sales, fees and refunds and reconciles it in their accounting software.

**My assumptions:** you'd sell a subscription app to small businesses, Xero first (guessing from your .nz address), built by you alone alongside other work. I found no files in the working folder, so I'm crediting you with no existing code or audience.

**Steelman:** the pain recurs every month, errors affect the books, and the answer can be checked to the cent. People already pay for tools that do this.

## Attack, weakest part first

**1. The basic job is already done for free.** Stripe says Xero [matches payouts to invoices by charge ID](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe), and the user clicks OK. Intuit reportedly has a free Stripe connector for QuickBooks too (secondary sources only).

**2. The gaps are narrow, and some are occupied.** Xero's auto-matching needs automatic payouts and one Stripe account per Xero organisation. [Synder's guide](https://synder.com/blog/how-to-reconcile-stripe-payments-in-xero/) says refunds, chargebacks, manual payouts and payments made outside Xero are still manual, though Synder sells the fix. A [Xero feature request](https://productideas.xero.com/forums/939198-for-small-businesses/suggestions/46753834-stripe-support-stripe-alternative-currency-payou) describes currency fees leaving matches short. I don't know how many people hit any of these.

**3. Competitors are plentiful.** They include [Synder](https://synder.com/pricing/) (from $65/month), [Acodei](https://www.acodei.com/pricing) (from $12, QuickBooks), [Commerce Sync](https://apps.xero.com/us/app/stripe-by-commerce-sync) and a [free script on GitHub](https://github.com/TylerNguyennn/stripe-payout-reconcile) that I haven't tested. I found no shutdowns, which doesn't show there were none. Stripe also [bought a reconciliation company, Recko](https://stripe.com/en-gr/newsroom/news/recko), in 2021.

**4. No moat.** Both APIs are open to anyone, and Xero or Stripe can close a gap themselves. Each unusual case you support adds upkeep. Trust and bookkeeper referrals could protect you, but you'd have to earn them.

**5. Base rate (from memory):** most solo-built accounting add-ons stay small. I have no reliable figure.

**6. Time:** support peaks at month end, and a wrong entry in someone's books is urgent. It will interrupt your main work.

## Envelope

| Input | Figure |
|---|---|
| Price | US$15/month (guess) |
| Build to first usable version | 4–8 weeks (guess) |
| Monthly churn | 4% (guess) |
| Customers for US$4,500/month | 300 |
| New customers needed just to hold 300 | 12 a month |
| Time to first paying user | 2–4 months (guess) |

[Xero's developer pricing](https://developer.xero.com/pricing) is free up to 5 connections and A$35/month up to 50. Going past 50 takes the A$245/month tier, which is also the lowest that can list in the App Store. The fee is affordable at 300 customers. Finding those customers is the hard part, and I have no figure for what that costs.

## Dead in a year, probably because

1. Most prospects found Xero's free matching good enough.
2. You couldn't reach the few with messy payouts cheaply, or they already used Synder or their bookkeeper's workaround.
3. Edge cases (currencies, disputes, several accounts) ate your time at a price too low to pay for it.

## Cheapest test

Build nothing. This week, contact 25 Xero bookkeepers and ask:
- Which Stripe payout last failed to match, and why?
- How long does this take per client each month?
- What have you tried?

Then offer to fix one month by hand for NZ$100, paid up front.

**Pass:** at least 3 pay, and they share the same failure. **Drop date: Sunday 6 December 2026** if not.

## Verdict

**Kill the general matcher: the common case is free and the rest is contested; only a narrow, repeated failure that bookkeepers will pay for would reopen it.**

## Questions that would change this

- Have you hit this problem yourself, or seen a client hit it? What exactly broke?
- Do you already have access to bookkeepers or Stripe-heavy businesses?
- Is there one niche (such as multi-currency, or one Stripe account across several organisations) where you know existing tools fail?
- Would a small side income of under US$1,000 a month be enough? If so, the bar is much lower, though support still costs you time.
