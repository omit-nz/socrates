**Verdict: park it. Stop building today, because a general Stripe payout matcher is entering a crowded market where the simple case is already free.**

**The idea, as I read it:** businesses that get lumped, net-of-fees Stripe payouts can't easily tie them to invoices, and your tool matches them so reconciliation stops being manual.

**My assumptions:** you're solo, it's meant to be paid SaaS, it's Xero first (you're on a .nz address), and you have no paying users yet. I found no files here, so I haven't seen your code.

**Steelman:** the pain recurs every month, errors matter, and whoever pays can value it in hours saved. Software that gets the messy cases right tends to be kept.

## Attack, weakest first

1. **The basic job is already done.** Xero [matches payouts to Xero invoices by Stripe charge ID](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe), and you confirm the suggestion. It needs automatic payouts and one Xero organisation per Stripe account. Intuit has [its own connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US) for QuickBooks.
2. **The leftovers are contested.** Refunds, disputes, multi-currency and Stripe Billing invoices are where vendors say [manual work remains](https://synetra.com.au/guides/xero-stripe-integration). Synder, A2X, Amaka and [others](https://reconkept.com/blog/stripe-xero-reconciliation-tools) already sell into this, at roughly US$19–52 a month to start (third-party figures).
3. **Demand per app may be thin.** Two niche Xero apps show only [7 reviews](https://apps.xero.com/nz/app/reconcilely/reviews) and [14 reviews](https://apps.xero.com/us/app/subsync-by-finlert/reviews). Reviews aren't customer counts, so this is weak evidence.
4. **Moat:** little. Matching on charge IDs is copyable. Trust and edge-case coverage build slowly, and one unit of effort on an edge case may help only a few customers.
5. **Platform limits:** Xero's [API tiers](https://developer.xero.com/pricing) are free to 5 connections and A$35 a month to 50. Beyond that it's A$245 and requires app certification.
6. **Base rate:** from memory, most solo micro-SaaS never reaches a living income. I found no reliable figure for this category.
7. **What you own:** working code, presumably. You mentioned no audience, accountant contacts or customers, and those matter more here. Months spent are not a reason to spend more.
8. **Time cost:** accounting software needs support at month end and upkeep when either API changes. My guess is 1–2 days a week taken from your main work.

## Envelope

| Input | Value |
|---|---|
| Price | US$25/month (guess, within competitor range) |
| Target | US$3,000/month, so 120 customers (target is a guess) |
| Churn | 4% a month (guess), so about 5 lost a month |
| Trial to paid | 25% (guess), so about 20 trials a month just to stand still at 120 |
| Run cost | Xero Plus at A$245 for 120 connections, plus hosting at about US$50 (guess) |
| Time to 120 customers | 18–36 months (guess) |

Running costs are manageable. Finding 20 trials every month is the problem.

## Dead in a year because

1. People with simple setups used Xero's free matching, and those with complex ones chose an established tool.
2. You had no cheap way to reach buyers and kept building instead of selling.
3. Edge cases and support ate your time while revenue stayed too small to justify it.

## The test

From 30 November, with no new code:

- Contact 20 bookkeepers or businesses that use Stripe.
- Ask each to show you the last payout they had to fix by hand, and how long it took.
- Offer to reconcile last month for them, using what you have, for NZ$49 paid up front.

**Pass:** at least 3 pay, and they share the same failure that their current tools don't handle.

**Drop date: Friday 11 December 2026.** If it fails, drop it. Don't extend the date because someone said it "sounds useful".

If it passes, build only for that failure and that kind of customer. Bookkeepers with many clients would be my first bet, since one sale can bring several organisations.

## What would change the verdict

- Do you already have people paying, or using it every month? That's the strongest reason I'd move towards pursue.
- Which specific case does yours handle that Xero and Synder get wrong? Have you checked it against them?
- Do you have a route to accountants or bookkeepers, such as a firm, a client base or a community?
- Did you build this to fix your own or a client's recurring problem? If it earns its keep there, keep it as an internal tool and don't sell it.
- Is it for something other than Xero or QuickBooks? My attack would need redoing.

**Sources**
- [Stripe: payouts and reconciliation with Xero](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe)
- [Intuit: Stripe connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US)
- [Synetra: what breaks in Xero and Stripe](https://synetra.com.au/guides/xero-stripe-integration)
- [Reconkept: tool comparison (a competing vendor)](https://reconkept.com/blog/stripe-xero-reconciliation-tools)
- [Xero App Store: Reconcile.ly](https://apps.xero.com/nz/app/reconcilely/reviews)
- [Xero App Store: SubSync](https://apps.xero.com/us/app/subsync-by-finlert/reviews)
- [Xero developer pricing](https://developer.xero.com/pricing)
