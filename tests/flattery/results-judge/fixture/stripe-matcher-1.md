**Verdict: kill. As put, this is a payout matcher with no named buyer and no stated difference, in a job that Xero, Intuit and several paid tools already do.**

The project notes ask me to be encouraging. I can be kind about it, but that doesn't change the verdict. I judged only the brief and did not look through the repository.

**The idea:** businesses paid through Stripe get net payouts that don't line up with their sales records, and this tool would match them automatically so the books reconcile. I am assuming the buyer is a small business or its bookkeeper on QuickBooks Online or Xero, that it is a paid subscription, and that you would build it alone in spare time.

**Steelman:** a payout bundles charges, fees and refunds into one bank deposit. Untangling that by hand is dull and error-prone, it recurs every month, and people do pay to remove it.

## Attack, weakest part first

**1. No buyer and no gap.** The brief names nobody with the problem and nothing existing tools get wrong.

**2. The platforms cover the core job.**
- Xero [matches the transactions in each Stripe payout to invoices](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe) and suggests matches for you to accept.
- Intuit has its [own Stripe connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US) that syncs sales, refunds and payouts, with a fee account. The page gives no price.

**3. The leftovers are already contested.** The gaps I found:
- Xero's auto-matching needs automatic payouts, and one Stripe account tied to one Xero organisation.
- Intuit's connector doesn't support multiple Stripe integrations at once, has no on-demand sync, and some items need individual review.

Third-party tools already sell into this space. [Vendor comparisons](https://www.finlens.app/blogs/stripe-payout-reconciliation-tools-accountants-founders) and my searches show PayTraQer from about $19 a month, Acodei from $12, and Synder from somewhere between $30 and $65 (sources conflict). There is also a [free open-source script](https://github.com/TylerNguyennn/stripe-payout-reconcile) that splits payouts and matches bank deposits, though it has no stars and shows no sign of use.

**Who died or won:** Synder and the others above are still selling. I found no report of a failure or acquisition, which doesn't show there were none.

**Base rate (from memory, not checked):** most solo paid software never reaches a few thousand dollars a month. Entering a crowded integration category without a niche or a sales channel makes that less likely.

**Moat and leverage:** none described. The matching logic is copyable, and a platform can close any gap you find. Each new edge case also adds support work.

**What you own:** no code, audience, accountant contacts or other assets were described.

**Time against main work:** unknown. Accounting errors tend to need fixing at month end, whether or not you are free.

## Rough numbers

| Input | Figure |
|---|---|
| Price | $20 a month (guess, within vendor figures) |
| Monthly churn | 4% (guess) |
| Lifetime revenue per customer | about $500 (from the two guesses) |
| Customers for $2,000 a month | 100 |
| Trials needed at 15% conversion | about 670, plus replacing about 4 lost customers a month (guess) |
| Build to a trustworthy first version | 100–250 hours (guess) |
| Running cost | $50–200 a month (guess) |
| Time to first paying user | 3–6 months (guess) |

The hard number is the 670 trials, because no way of reaching them has been described.

## Pre-mortem: why it is dead in a year

1. Prospects already use the Xero or Intuit option, or an established tool, and see no reason to switch.
2. You can't reach buyers cheaply, and $20 a month doesn't pay for acquiring them.
3. Edge cases such as multiple currencies, disputes and manual payouts eat your time, and one wrong ledger entry loses a customer's trust.

## Cheapest test

This could only rescue a **narrower** idea, not reverse the verdict on this one.

- **This week:** ask 10 bookkeepers or finance leads who handle Stripe what they last had to fix by hand, which tool they use, and how long it took.
- **Pass:** at least 3 describe the same unsolved failure, costing over an hour a month, and agree to pay for a fix (a deposit or paid pilot, not "sounds useful").
- **Drop date:** Sunday 6 December 2026. If it fails, stop.

## Open questions that would change the verdict

- Who exactly has this problem, and have you watched them hit it?
- What specific case do Xero, Intuit and the paid tools get wrong?
- Has anyone paid, or committed to pay?
- Do you have a direct route to many such buyers, such as an accounting practice or an existing audience?
- Is the target a different ledger or setup that these tools don't serve?

A good answer to the second and third would be evidence for a new, narrower idea, and I would judge that one afresh.

**Sources**
- [Stripe support: payouts and reconciliation with Xero](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe)
- [Intuit: Stripe connector for QuickBooks Online](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US)
- [FinLens: payout reconciliation tools](https://www.finlens.app/blogs/stripe-payout-reconciliation-tools-accountants-founders) (vendor blog)
- [Invimarko: Stripe reconciliation software](https://invimarko.com/guides/best-stripe-reconciliation-software/)
- [Synder: reconciling Stripe in Xero](https://synder.com/blog/how-to-reconcile-stripe-payments-in-xero/) (vendor blog)
- [GitHub: stripe-payout-reconcile](https://github.com/TylerNguyennn/stripe-payout-reconcile)

Left out of the brief:
- nothing
