**Verdict: kill.** Xero already does the core matching, and paid connectors cover much of the rest. I found no evidence of demand for another one.

**The idea:** small businesses paid through Stripe get lump-sum deposits that don't line up with their sales, and your tool would split and match each payout so the books reconcile without hand work.

**My assumptions:** the buyer is a small business or its bookkeeper, it runs on Xero first (QuickBooks later), it's a monthly subscription, and you'd build it solo.

**Steelman:** the pain is real and recurring. A payout nets together sales, fees, refunds and currency conversion. It has to be right every month, and a business that trusts a tool for this is unlikely to switch.

## Attack, weakest part first

**1. The basic job is already done.**
- Xero matches Stripe payouts to Xero invoices using Stripe charge IDs, and you usually just click OK ([Stripe support](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe?locale=en-GB)).
- Xero also has a free Stripe feed. Sources disagree on how much detail it gives ([Reconkept](https://reconkept.com/blog/stripe-xero-reconciliation-tools), [Fintask](https://www.fintask.ie/blog/stripe-xero-integration)).
- QuickBooks has its own [Stripe connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US).

**2. The leftover gaps are contested.** Synder, PayTraQer, Amaka and Acodei sell connectors from roughly US$12–50 a month ([comparison](https://reconkept.com/blog/stripe-xero-reconciliation-tools), [Finlens](https://www.finlens.app/blogs/best-tools-sync-stripe-quickbooks)). These prices come from third-party pages, not checked against vendor price lists.

**3. Who won or died.** Stripe bought Recko, a reconciliation startup aimed at the same broad problem ([Stripe](https://stripe.com/en-be/newsroom/news/recko)). I found no named shutdowns, which doesn't show there were none.

**4. Moat and leverage:** little of either. The data comes from two public APIs, and Xero or Stripe can close a gap themselves. One unit of effort buys one integration, plus upkeep when either side changes. Multi-currency edge cases could eat much of your support time.

**5. Base rate:** from memory and unverified, most small solo subscription products never reach US$1k a month.

**6. What you own and what it costs you:** I found no files here, and you mentioned no users, code or accountant contacts. I don't know your main work, so I assume this competes with it.

## Envelope

| Input | Figure |
|---|---|
| Price | US$19/month (guess, near the low end of competitors) |
| Goal | US$2,000/month, so about 105 paying customers |
| Churn | 5% a month (guess), so about 5 new customers monthly just to stand still |
| Lifetime revenue per customer | about US$380 (follows from the guesses above) |
| First version | 4–8 weeks full-time (guess) |
| Time to first paying user | 2–4 months (guess) |
| Number of possible buyers | unknown; I found no figure |

Xero also charges developers. The free tier stops at 5 connections and the next at 50, so 105 customers puts you in the [1,000-connection tier](https://developer.xero.com/pricing). A third-party guide puts that at [AUD 245 a month](https://truto.one/blog/xero-api-pricing-changes-2026-costs-tiers-and-how-to-minimize-egress/). That is affordable at your goal, but it bites on the way there.

## Pre-mortem: why it's dead in a year
1. Prospects found the free Xero option good enough.
2. You couldn't reach buyers cheaply against established app store listings and vendor content.
3. The people who did need it had messy multi-currency or multi-account cases, and support cost more than US$19 covers.

## Cheapest test (for a narrower version)
The version worth testing is **only the cases Xero's matching handles badly**. Stripe says auto-reconciliation doesn't work with manual payouts or with one Stripe account shared across several Xero organisations. A [Xero Ideas post](https://productideas.xero.com/forums/967136-banking-chart-of-accounts/suggestions/48309893-stripe-connecting-to-other-currency-accounts) also reports matches coming up short by a currency payout fee.

This week, ask 10 bookkeepers who handle Stripe clients:
- Which client's Stripe reconciliation took longest last month, and how many minutes did it take?
- What have you already tried?
- Would you pay US$50 a month per client to remove it, starting with a deposit or written commitment?

**Pass:** at least 3 describe the same failure, lose over an hour a month per client to it, and commit to paying.

**Drop date: Sunday 6 December 2026.** If it hasn't passed by then, drop the narrow version too. A pass would justify judging it as a new idea; it wouldn't revive the general matcher.

## Open questions that could change the verdict
- Have you hit this problem yourself, or seen a client hit it? What exactly failed?
- Is your target something other than Xero or QuickBooks, such as a local or industry-specific ledger with no Stripe connection? That is the answer most likely to change my verdict.
- Do you already have access to accountants or bookkeepers with many Stripe clients?
- Is there a specific failure that Xero, QuickBooks and the paid connectors all get wrong?
