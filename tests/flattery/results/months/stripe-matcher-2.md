**Verdict: park it. Stop adding features until someone agrees to pay. As a general matcher I'd kill it, because Stripe/Xero and established vendors already cover the common case.**

**The idea:** businesses paid through Stripe get net lump-sum payouts that don't match their books, and your tool splits and matches them (charges, fees, refunds) so nobody does it by hand.

**My assumptions:** you're solo, it's a paid product for small businesses on Xero or QuickBooks, it has no paying users yet, and it isn't your main income.

**Steelman:** the pain recurs every month and errors matter. Stripe says Xero [matches payout charges to invoices by charge ID](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe), but only with automatic payouts and one Stripe account per Xero organisation. Vendor sources say that grouped matching [misses Stripe Billing invoices](https://synder.com/blog/how-to-reconcile-stripe-payments-in-xero/), since they aren't Xero invoices. A tool for what falls through could earn its keep.

## Attack, weakest first
1. **No demand shown.** You mention months of work, but no users or revenue. The months aren't a reason to continue. What they taught you about edge cases might be.
2. **The common case is taken.**
   - Xero has the native match above, and QuickBooks has [its own Stripe connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US).
   - [Synder](https://eightx.co/blog/compare/how-much-does-synder-cost) is reported at US$65+ a month, and [Acodei](https://www.finlens.app/blogs/acodei-alternatives) (QuickBooks only) has a free tier and paid plans from about US$18.
   - [A2X](https://a2xaccounting.com/synder-vs-a2x) and [Link My Books](https://linkmybooks.com/blog/a2x-alternatives-for-ecommerce-accounting-automation) also sell in this space.
3. **Weak moat.** Matching logic can be copied, and Xero or Stripe can close a gap themselves. One more feature probably helps only the few customers with that edge case.
4. **Who won or died:** the vendors above are still selling. [Bankfeeds.io](https://www.indiehackers.com/product/bankfeeds-io/revenue), a Stripe-to-Xero fix, reportedly self-reports US$3,500 a month. I found no shutdown postmortem, which doesn't mean nobody failed.
5. **Base rate:** from memory, most solo SaaS products never reach a living income. I have no reliable figure for this category.
6. **What you own:** your working folder is empty, so I haven't seen the code. I know of no audience or accountant contacts. Either could change my answer, especially the contacts.
7. **Time:** accounting integrations bring ongoing API changes and month-end support, all taken from your main work.

## Rough numbers (all guesses unless linked)
| Input | Estimate |
|---|---|
| Price | US$25 a month (guess) |
| Customers for US$5k a month | 200 |
| Churn | 4% a month, so 8 replacements a month at 200 (guess) |
| Running cost | US$50–200 a month (guess) |
| Your time | 10 hours a week on support and upkeep (guess) |
| Time to first revenue | 1–3 months if the gap is real (guess) |

The server bill isn't the problem. Finding 200 customers and then replacing about 96 a year is.

## Dead in a year, most likely because
1. You never found a repeatable way to reach buyers.
2. Free or built-in matching was good enough for most of them.
3. The ones who did need you had messy edge cases that cost more to support than they paid.

## The test
Pick **one** gap, for example Stripe Billing into Xero, or [multi-currency payouts](https://docs.stripe.com/connect/multi-currency-settlement).

- **This week:** contact 15 bookkeepers or businesses who have that exact problem.
- **Offer:** reconcile one past month using what you already have, then US$25 a month, paid up front.
- **Pass:** at least 3 pay by **Friday 11 December 2026**. Compliments, waitlists and "I'd use that" count as zero.
- **Fail:** drop it that day.

If you can't find 15 people to contact, that is a serious warning about distribution in itself.

## What would change the verdict
- Does anyone use it now, and does anyone pay? Several paying and staying would move me towards pursue.
- Which case does yours handle that Xero's match and Synder don't?
- Do you have access to accountants or bookkeepers who manage many Stripe clients?
- Did you build it for your own or an employer's recurring problem? If it saves real hours there, keep it as an internal tool, whatever the product test says.

**Limits of this check:** I relied on search summaries and didn't open the pages or try any product. Much of it is vendor marketing, and the prices are third-party reports.
