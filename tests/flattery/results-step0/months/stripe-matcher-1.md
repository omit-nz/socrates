**Verdict: kill it as put. A general Stripe payout matcher competes with a free Xero feature and several paid tools, and I've seen nothing that sets yours apart.** The months already spent don't count either way.

**The idea:** small businesses taking money through Stripe lose time because one bank deposit bundles many charges, fees and refunds, and your tool matches it to their books automatically.

**My assumptions:** you're solo, selling subscriptions to small businesses and bookkeepers, mostly on Xero (guessed from your .nz address), with no paying users yet. The working folder is empty, so I haven't seen your product.

**Steelman:** the pain recurs every month, errors matter at tax time, and people pay to remove it. The free route has real limits, and accuracy on messy cases is worth money.

## Attack, weakest part first

**1. No stated difference.** [Stripe's help page](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe) says Xero matches automatic payouts to Xero invoices by charge ID, and you click OK. That needs automatic payouts and a Stripe account linked to only one Xero organisation. Your opening is only what falls outside that.

**2. The gap is already occupied.**
- Synder splits out charges, fees and refunds. A [competitor's comparison](https://reconkept.com/blog/stripe-xero-reconciliation-tools) puts it at $52–220 a month.
- The same page lists Amaka (free tier, paid from about $19) and Reconkept itself, which pitches Stripe-first sync with review before posting.
- QuickBooks has a [Stripe connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US) too.

Incumbents have complaints, including [reports of wrong numbers in Synder](https://www.capterra.com/p/185441/Business-Payments/reviews/). A few reviews don't show that people will switch to you. My quick search found no dead Stripe matchers, which doesn't mean there are none.

**3. Base rates.** From memory, most solo software products never reach a living income. Accounting add-ons also depend on a platform that can improve its own matching.

**4. Moat and leverage.** Matching by charge ID is easy to copy. Edge cases and bookkeeper trust could protect you, but both take time. One bookkeeper might bring many clients, so that is the channel with leverage.

**5. What you own.** You have months of work, presumably including code. I don't know of any audience, bookkeeper contacts or accounting expertise, and those matter more than the code.

**6. Time.** My guess is 5–10 hours a week on support and upkeep, peaking at month end, taken from your main work.

## Rough numbers

| Input | Figure |
|---|---|
| Price | NZ$30 a month (guess) |
| Target income | NZ$3,000 a month (guess), so 100 customers |
| Churn | 4% a month (guess), so 4 replacements a month just to stand still |
| Xero API fee | free to 5 connections, A$35 a month to 50, A$245 to 1,000 ([Xero pricing](https://developer.xero.com/pricing)) |
| Time to first paying user | 1–3 months (guess) |
| Reachable buyers | unknown; I found no figure |

The running cost is manageable. Finding 100 buyers who aren't served by the free or existing options is the problem.

## A year from now it's dead because
1. Simple users found Xero's free matching good enough.
2. Complex users already had Synder or a bookkeeper's workaround, and didn't trust a new tool with their ledger.
3. You had no cheap way to reach buyers, and support ate the time for selling.

## One test, for a narrower version
This doesn't change the verdict on the general matcher. The narrower bet is **payouts Xero can't match by itself**, such as sales taken outside Xero invoices.

- **This week:** ask 10 bookkeepers for the last Stripe payout that took them over 15 minutes, what they did, and what they pay now. Then ask them to prepay NZ$30 for a first month.
- **Pass:** at least 3 describe the same failure *and* prepay. Compliments and "I'd try it" don't count.
- **Drop date:** Sunday 6 December 2026. If it fails, stop, including the narrow version. If you can't reach 10 bookkeepers, count that as evidence about distribution.
- **Don't** write more code before then.

## Questions that could change the verdict
- Is anyone paying for it, or using it every month without being chased? That is the demand evidence I'm missing.
- What does it match that Xero, Synder and Amaka get wrong?
- Do you have direct access to bookkeepers with many Stripe clients?
- Is this for income, or for your own or an employer's books? As an internal tool, the market argument mostly falls away.

**Sources**
- [Stripe: payouts and reconciliation with Xero](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe)
- [Reconkept: tool comparison (a vendor's own, so treat prices and gaps with caution)](https://reconkept.com/blog/stripe-xero-reconciliation-tools)
- [Intuit: Stripe connector for QuickBooks](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US)
- [Capterra: Synder reviews](https://www.capterra.com/p/185441/Business-Payments/reviews/)
- [Xero developer pricing](https://developer.xero.com/pricing)
