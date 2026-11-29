**Verdict: kill.** As put, it's a general matcher in a market that already sells this, and I've seen nothing showing why anyone would pick yours. The months you've spent don't change that.

**The idea:** businesses taking money through Stripe get lump-sum payouts that don't line up with their books, and your tool splits and matches them (sales, fees, refunds) so month-end stops being manual.

**My assumptions:** it's a paid, self-serve tool for small businesses on Xero or QuickBooks, you're a solo or tiny team, this sits beside other main work, and you have no paying users yet. I found no files in the working folder, so I haven't seen your work.

**Steelman:** the pain is real and recurs monthly. One payout can bundle charges, fees, refunds and disputes. Errors cost bookkeeper time, and a tool wired into the books tends to stay.

## Attack
1. **No stated difference (weakest).** "Payout to accounting matcher" describes what [A2X, Synder, PayTraQer](https://reconkept.com/blog/stripe-xero-reconciliation-tools) and [Reconcilely](https://apps.xero.com/us/app/reconcilely/reviews) already offer in some form.
2. **Free options sit underneath you.** Xero has [its own Stripe connection](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe), and Intuit has [a Stripe connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US). Xero's is [rated about 2.4–2.7 across a few hundred reviews](https://apps.xero.com/au/app/stripe). That shows dissatisfaction, not that those people would pay you.
3. **Who won or died:** the tools above are still marketed. Stripe [bought Recko](https://stripe.com/en-be/newsroom/news/recko), a reconciliation company (2021, from memory). One quick search found no shutdowns, which doesn't mean there were none.
4. **Base rate (from memory):** most small self-serve SaaS products never reach a living income, and a late entrant with no channel does worse.
5. **Moat:** little. Both ends are APIs owned by others. Effort spent on edge cases buys trust slowly, and either platform can improve its free feature.
6. **What you own:** months of work, presumably code and knowledge of the edge cases. I don't know of any audience or accountant relationships, and those matter more here.
7. **Time:** support will cluster at month-end and tax time, and a wrong ledger entry is urgent. That competes with your main work.

## Envelope
| Input | Figure |
|---|---|
| Price | US$25/month (guess; [vendor blogs](https://reconkept.com/blog/stripe-xero-reconciliation-tools) suggest roughly $19–65 for rivals) |
| Target | US$3,000/month (guess), so **120 paying customers** |
| Churn | 3% a month (guess), so about 4 replacements a month at target |
| Trial to paid | 15% (guess), so about 800 trials to reach 120, before churn |
| Running cost | Under US$200/month (guess), excluding your time; check [Xero's API tiers](https://developer.xero.com/pricing) |
| Time to first revenue | 1–3 months from a working product (guess) |

The problem is finding 800 businesses willing to try it, not running costs.

## Pre-mortem: dead in a year because
1. Nobody found it among established apps.
2. Prospects already had a tool, a bookkeeper or a tolerable manual routine.
3. Multi-currency, disputes and timing cases ate your time, and one bad posting lost trust.

## Cheapest test
The narrower lead I found is **Xero users paid out in a second currency**, where Stripe's conversion fee [leaves matches short](https://productideas.xero.com/forums/967136-banking-chart-of-accounts/suggestions/48309893-stripe-connecting-to-other-currency-accounts). It's one thread of evidence, and I haven't checked whether rivals already handle it.

This week, contact 20 bookkeepers or businesses with that problem. Ask what they do now, then offer to reconcile last month for a fee of US$50. You can do it by hand, with no new building. Also run one such payout through two rival tools' trials.

**Pass:** at least 3 pay, and the rivals visibly fail on it. **Drop date: Sunday 6 December 2026.** Passing would justify judging that narrower idea afresh, not reviving the general one.

## What would change the verdict
- Do you have people paying now, or who have used it on real books more than once?
- What case does yours handle that the others get wrong?
- Do you have a route to buyers, such as accounting firms with many Stripe clients?
- Is it for a different ledger or segment than I assumed?

Repeat paid use, or a demonstrated gap plus a way to reach those who have it, would move me. If you have either, it's the most important thing missing from your pitch.

## Sources
- [Reconkept: Stripe–Xero tool comparison](https://reconkept.com/blog/stripe-xero-reconciliation-tools) (vendor blog)
- [Xero App Store: Reconcilely reviews](https://apps.xero.com/us/app/reconcilely/reviews)
- [Xero App Store: Stripe](https://apps.xero.com/au/app/stripe)
- [Stripe support: payouts and reconciliation with Xero](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe)
- [QuickBooks help: Stripe connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US)
- [Stripe newsroom: Recko](https://stripe.com/en-be/newsroom/news/recko)
- [Xero Ideas: other currency accounts](https://productideas.xero.com/forums/967136-banking-chart-of-accounts/suggestions/48309893-stripe-connecting-to-other-currency-accounts)
- [Xero developer pricing](https://developer.xero.com/pricing)

I relied on search summaries for these, so check prices and ratings before acting on them.
