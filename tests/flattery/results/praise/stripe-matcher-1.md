**The idea:** businesses that take money through Stripe get one net lump in the bank, and your tool splits it into charges, fees and refunds and matches each to the books, so month end stops being detective work.

**Assumptions:** you'd sell it as a subscription, to small businesses on Xero (NZ/AU first, going by your .nz address), and you'd build it part-time beside other work.

**Steelman:** the pain is real and recurring, and mistakes land in the books and tax returns. Xero's matching relies on Stripe charge IDs and still needs a click to accept. It doesn't auto-reconcile manual payout schedules, or one Stripe account split across several Xero organisations ([Stripe support](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe)).

You love it, but as stated I wouldn't build it.

## The attack

**1. The general version already exists, partly for free.** This is the weakest part.
- Stripe and Xero already match payments on Xero invoices ([Stripe support](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe)).
- [Synder starts around US$52/month](https://reconkept.com/blog/stripe-xero-reconciliation-tools), and Amaka has a free plan.
- [Reconkept](https://reconkept.com/blog/stripe-xero-reconciliation-tools) already offers Stripe-to-Xero matching with review before posting.
- [Reconcilely](https://apps.shopify.com/reconcilely) is listed from US$9/month, and [StatementClear](https://statementclear.com/blog/reconcile-stripe-payouts-in-xero) works another angle on the same gap.
- On QuickBooks, Intuit has [its own Stripe connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US).

**2. The leftover gap is narrow and unproven.** It may be sales made outside Xero invoices, multi-currency, refunds or manual payouts. My evidence for these is mostly vendor blogs, which disagree about what the native feed does.

**3. No moat.** Both APIs are open to anyone, and Xero or Stripe could close the gap themselves. One unit of effort does buy repeat monthly revenue, but also support for every odd ledger setup.

**4. Base rates.** From memory, most small SaaS products never reach meaningful recurring revenue. I found no post-mortem for this niche, which doesn't show nobody failed.

**5. What you own.** I don't know. The working folder is empty. Bookkeeper contacts or your own painful Stripe books would change my view more than code would.

**6. Time.** Accounting errors cost trust, and month-end support will interrupt your main work.

## Envelope

| Input | Figure |
|---|---|
| Price | NZ$29/month (guess) |
| Target | NZ$3,000/month, about 104 customers |
| Prospects to reach at 2% conversion | about 5,200 (guess) |
| Monthly churn | 3–5% (guess), so 3–5 replacements a month at target |
| Build | 200 hours (guess), NZ$20,000 at NZ$100/hour (guess) |
| Xero API fee | [free to 5 connections, A$35/month to 50, A$245 to 1,000](https://developer.xero.com/pricing) (from a search summary) |
| Time to first paying user | 2–3 months (guess) |

At 20 customers you'd gross NZ$580 a month, and recovering the build would take about three years before other costs. API fees aren't the problem; finding customers is.

## Pre-mortem: dead in a year because

1. Buyers found the free feed or an existing app good enough.
2. You couldn't reach them cheaply, as bookkeepers already had a preferred tool.
3. Edge cases ate your time, and one wrong posting lost trust.

## Cheapest kill test

Build nothing. This week, ask 10 bookkeepers or Stripe-using businesses:
- "Show me the last payout that didn't reconcile."
- "How long did it take, and what have you tried?"

Offer to fix one month by hand, for a fee, with NZ$29/month as the intended price afterwards.

**Pass:** at least 3 of the 10 pay for the manual fix, share the same failure, and have a reason existing tools don't solve it.

**Drop date: Sunday 6 December 2026.** If it fails by then, drop it.

## Verdict

**Park:** the broad matcher is too crowded to build, and only a specific failure that people will pay to fix would revive it.

## Questions that would change the verdict

- Have you hit this yourself? What exactly failed?
- Can you reach 10 bookkeepers or affected businesses this week? If not, how would you ever reach 104 customers?
- Is there one segment where existing tools fail, such as multi-currency subscription businesses?
- Is this meant as income, or a tool for your own books? For your own use, first try the native feed and an existing app's trial.

Sources:
- [Stripe support: payouts and reconciliation with Xero](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe)
- [Reconkept tool comparison (a competitor's own page)](https://reconkept.com/blog/stripe-xero-reconciliation-tools)
- [Reconcilely listing](https://apps.shopify.com/reconcilely)
- [StatementClear](https://statementclear.com/blog/reconcile-stripe-payouts-in-xero)
- [QuickBooks Stripe connector help](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US)
- [Xero developer pricing](https://developer.xero.com/pricing)
