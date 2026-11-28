**Verdict: kill. As a general Stripe-to-accounting matcher, it competes with free built-in options and established paid tools, and I've seen nothing showing that anyone needs yours.** The months you've put in don't change that either way.

**The idea:** businesses paid through Stripe get one net lump in the bank, and your tool splits it into sales, fees and refunds and matches them in their accounts, saving hand work.

**Assumptions:** the buyer is a small business or its bookkeeper, the ledger is Xero (maybe QuickBooks), it's a paid subscription, and you have no paying users yet. I found no docs or config files in the working directory, so I haven't seen your work.

**Best case for it:** the pain recurs every payout, mistakes show up in the books, and bookkeepers can bring many clients. Multi-currency and unusual payout setups are still awkward.

## Attack, weakest first

1. **The common case is already covered.** Stripe says its Xero integration [matches payouts to invoices by charge ID](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe?locale=en-GB), with fees recorded for invoices paid online. Stripe also provides an [itemised payout report](https://docs.stripe.com/reports/payout-reconciliation).
2. **The gaps are narrower and contested.** The native route doesn't support manual payouts or one Stripe account across several Xero organisations. Paid tools include [Synder](https://synder.com/blog/how-to-reconcile-stripe-payments-in-xero/) (147 Xero store reviews at 4.7, across many platforms), PayTraQer, Acodei and others, with [listed entry prices of about US$12–52 a month](https://reconkept.com/blog/stripe-xero-reconciliation-tools) in vendor-blog roundups.
3. **Who won or died:** Recko, a larger-scale reconciliation company, was [bought by Stripe in 2021](https://stripe.com/en-be/newsroom/news/recko). My search found no post-mortem of a failed small matcher, which doesn't mean none failed.
4. **Base rate (from memory):** most small self-serve SaaS products never reach a few thousand dollars of monthly revenue.
5. **Moat:** thin. The data comes from APIs anyone approved can use. Each new edge case you handle may help only a few customers. Trust with bookkeepers could be an advantage, if you have it.
6. **What you own:** months of work, presumably code. You haven't mentioned users, an accounting audience or a practice that would pilot it.
7. **Time:** support will cluster around month-end, and accounting errors are urgent. That comes out of your main work.

## Rough numbers

| Input | Figure |
|---|---|
| Price | US$25/month (guess, within listed range) |
| Target revenue | US$5,000/month (guess) |
| Customers needed | 200 |
| Monthly churn | 4%, so 8 replacements a month (guess) |
| Trials needed | 40 a month at 20% conversion (guess) |
| Xero platform fee | [A$245/month plus certification](https://developer.xero.com/pricing) above 50 connections |
| Other running costs | US$100–300/month (guess) |
| Time to first paid result | 1 week by hand (guess) |

The hard number is 40 trials every month. I see no channel for them yet.

## Dead in a year because

1. People with simple setups use the free route, and you never reach them with a reason to pay.
2. People with messy setups already use an established tool and won't move their books to a new one.
3. Edge cases and support eat your time while sales stay too small to justify it.

## Cheapest test

This tests a narrower version: **one gap you choose**, such as multi-currency payouts in Xero.

- Stop building for the week.
- Approach 15 bookkeepers or businesses that have that exact problem.
- Offer to reconcile one month by hand for US$50, paid up front.
- **Pass:** at least 3 pay, and at least 2 say existing tools failed them on this.
- **Drop date: Monday 7 December 2026**, if it fails.

A pass would justify looking at the narrow product. It wouldn't rescue the general one.

## What would change the verdict

- Do you have people paying now, or who have paid? Real retained revenue would be the strongest reason to reverse this.
- What does yours do that Stripe's integration and Synder can't, and who has told you they need it?
- Which ledger is it? My checks were mostly on Xero, so QuickBooks is less tested.
- Do you have a route to many bookkeepers, such as your own practice, clients or a partner?

**Sources**
- [Stripe: payouts and reconciliation with Xero](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe?locale=en-GB)
- [Stripe: payout reconciliation report](https://docs.stripe.com/reports/payout-reconciliation)
- [Synder: reconciling Stripe in Xero](https://synder.com/blog/how-to-reconcile-stripe-payments-in-xero/)
- [Xero App Store search result for Stripe](https://apps.xero.com/au/app/stripe)
- [ReconKept: tool comparison (a competitor's blog)](https://reconkept.com/blog/stripe-xero-reconciliation-tools)
- [Stripe: Recko acquisition](https://stripe.com/en-be/newsroom/news/recko)
- [Xero developer pricing](https://developer.xero.com/pricing)

The Synder review count came from a search summary of Xero store listings; I didn't open the listing itself.
