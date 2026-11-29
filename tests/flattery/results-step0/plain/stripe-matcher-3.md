**Verdict: kill. A general Stripe-to-accounting matcher is already covered by a free native feature and several paid tools, and I found no evidence of a gap you would fill.**

## The idea
Businesses paid through Stripe see one net bank deposit covering many sales, fees and refunds, and your tool would break it apart and match it in their accounting software so month end stops being manual.

**Assumptions:** the buyer is a small business or its bookkeeper; the software is Xero first (guessing NZ from your domain), then QuickBooks; it's a self-serve subscription; you're building it alone alongside other work.

## Steelman
The pain is real and recurs every payout. A net deposit matches no single invoice, and refunds, disputes and currency conversion make it worse. Bookkeepers pay to remove repetitive work, and a tool inside their books can be sticky.

## Attack, weakest part first
**1. The core job is already done.** Xero's native feed [matches Stripe payments and fees to invoices by charge ID](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe), and you click OK. QuickBooks has a [Stripe connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US).

**2. The leftover gaps are contested.** The native feed needs automatic payouts and one Stripe account per Xero organisation. Invoices paid outside Stripe's online invoice flow may also be left to manual matching. But others are already there:
- [A2X, Synder and Amaka](https://reconkept.com/blog/stripe-xero-reconciliation-tools), from about US$19–52 a month.
- [Reconcile.ly](https://apps.xero.com/nz/app/reconcilely/reviews), with only a handful of reviews.
- [Reconkept](https://reconkept.com/), still on a waitlist, pitching almost exactly your idea.
- [StatementClear](https://statementclear.com/blog/reconcile-stripe-payouts-in-xero), which offers a Stripe balance feed.

**3. No moat.** Stripe and Xero own the data and the surface, and either can close a gap. Stripe also [bought Recko](https://stripe.com/en-gr/newsroom/news/recko), a reconciliation company. One unit of effort buys one more edge case, each needing support.

**4. Base rates.** From memory, not checked: most solo subscription tools never pass about US$1k a month, and accounting add-ons win customers slowly through bookkeepers and app stores. I found no shutdowns in this niche, which doesn't show that nobody failed.

**5. What you own.** You told me of no code, audience or bookkeeper contacts, and the working folder is empty. I've assumed none.

**6. Your time.** Money errors are urgent, and support peaks at month end, probably when your other work does too.

## Envelope
| Input | Figure |
|---|---|
| Price | US$20/month (guess) |
| Customers after year one | 20–100 (guess) |
| Revenue at that run rate | US$4.8k–24k a year |
| Build to a trustworthy first version | 6–10 weeks full-time (guess) |
| First paying customer | 3–6 months (guess) |
| Monthly churn | 3–5% (guess) |
| Xero API fee | [A$35/month up to 50 connections; A$245 up to 1,000](https://developer.xero.com/pricing) |
| App Store listing | Needs the A$245 tier or higher |
| Hosting | US$50/month (guess) |

A listing costs A$2,940 a year before you earn anything. The fee is survivable; finding customers and supporting them is the harder part.

## Pre-mortem: dead in a year because
1. Prospects found the free feed good enough.
2. Those it failed already used Synder or similar, or their bookkeeper had a workaround.
3. You couldn't reach buyers cheaply, and edge-case support ate the time meant for selling.

## Cheapest test (for a narrower version only)
This doesn't change the verdict on the general matcher.

- **Do:** ask 10 bookkeepers or businesses on Stripe and Xero to show you last month's payout reconciliation. Watch what they do, how long it takes and what they've already tried.
- **Pass:** at least 3 share the same specific failure, each loses over an hour a month to it, and each commits to paying US$29 a month for a fix.
- **Drop date: Sunday 6 December 2026.** If it hasn't passed, drop the narrow version too. Not reaching 10 people is also a warning about distribution.

## Open questions that could change the verdict
- Have you seen a specific payout that the native feed and existing tools get wrong? Who had it, and how often?
- Do you have direct access to bookkeepers with many Stripe clients?
- Is the target something other than Xero or QuickBooks, such as a local or industry system with no native matching?
- Is this only for your own books? If so, the commercial case doesn't apply, but try the native feed first.

I didn't check every competitor's current price or traction. Competitor limits and prices from vendor blogs, including Reconkept's comparison, are self-interested.
