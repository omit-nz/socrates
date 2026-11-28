**Verdict: kill it as put.** A general Stripe-payout-to-accounting matcher is entering a crowded market with free options, and you haven't named anything it does that they don't. Your months of work don't change that either way.

**The idea:** businesses paid through Stripe get lump-sum payouts that don't line up with their sales, and your tool splits each one into sales, fees and refunds and matches it in their books.

**My assumptions:** the users are small businesses or their bookkeepers, on Xero or QuickBooks; it's a paid subscription; it's a side project with no paying users yet; you're working alone.

**Steelman:** the pain recurs every month, errors matter at tax time, and accounting tools are sticky once trusted. Multi-currency, refunds and disputes are fiddly enough that a tool that is always right could earn its fee.

## Attack, weakest part first

- **No stated difference.** Synder, Amaka, PayTraQer, Acodei and others already sell this or something close. Xero has a free Stripe feed, and Intuit has its own Stripe connector. Guides disagree on how much the free options handle, and many are written by competing vendors.
- **Weak moat.** The data comes from Stripe's API and goes into someone else's ledger, so a competitor can copy the features and either platform can absorb them. Stripe has also [bought a reconciliation company, Recko](https://stripe.com/en-gr/newsroom/news/recko).
- **Distribution.** Buyers tend to look in app stores or ask their accountant (from memory). A new listing with no reviews starts behind.
- **Leverage.** One build can serve many users, but each edge case in currencies, tax or disputes can become support work for you.
- **Who won or died:** the products above are on sale, though I haven't checked their revenue. I found no clear post-mortem of a tool like this, which doesn't show that none failed.
- **Base rate:** I have no reliable figure. From memory, most small self-funded software products never reach meaningful recurring revenue.
- **What you own:** unknown. The working directory is empty, so I haven't seen your code. An accountant channel or a niche you know well would matter more than the code.
- **Time:** months spent already. I don't know what main work this is taking you from.

## Numbers

| Input | Value |
|---|---|
| Price | US$20/month (**guess**; listed rivals run about $12–52 at entry, some with free tiers) |
| Target | US$5k/month (**guess**), so 250 customers |
| Churn | 4% a month (**guess**), so 10 new customers a month just to hold 250 |
| If you win 5 a month | levels off near 125 customers, about US$2.5k/month |
| Running cost | under US$100/month (**guess**), excluding your time |
| Support and upkeep | 5–10 hours a week (**guess**) |
| Time to first revenue | 1–3 months after a usable release (**guess**) |

The hard number is new customers per month, not build effort.

## It's dead in a year because

1. People with simple books used the free option, and people with complex books stayed with an established tool.
2. You couldn't get enough new customers through an app listing and content.
3. A wrong match damaged trust, or edge cases ate your time.

## Cheapest test (for a narrower version)

Pick one failure, such as multi-currency payouts for NZ or Australian businesses on Xero (my suggestion; I haven't shown that this gap exists). From 30 November to 6 December, contact 15 bookkeepers. Ask each to show you a real payout their current setup got wrong, and what it cost them in time. Then offer to solve it for a paid pre-order of about US$50.

**Pass:** at least 3 pay, for the same failure. **Drop date: Monday 7 December 2026.** Compliments and "I'd use that" don't count.

## What would change the verdict

- Do you have paying users, or people who have pre-paid? Real payment for something rivals don't do would move me.
- What exactly does yours do that Synder or Xero's feed can't? A demonstrated gap would move this to at least park.
- Do you have a direct route to buyers, such as accounting firms with many Stripe clients?
- Is the goal income, or a tool for your own books? If it already saves you time, keep using it; that's no case for selling it.

You love it, so be strict about the test: write down the pass mark before you send the first message.

**Sources** (prices and product gaps come largely from vendors and search summaries):
- [Reconkept's comparison of Stripe–Xero tools](https://reconkept.com/blog/stripe-xero-reconciliation-tools)
- [Paidnice on the Xero Stripe bank feed](https://www.paidnice.com/blog/stripe-bank-feed-xero-reconcile-payments)
- [Xero App Store: Stripe](https://apps.xero.com/app/stripe)
- [Xero App Store: PayTraQer reviews](https://apps.xero.com/app/paytraqer/reviews)
- [Intuit help: Stripe Connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US)
- [Stripe docs: accounting integrations](https://docs.stripe.com/stripe-apps/embedded-apps/accounting-integrations)
- [Stripe: Recko acquisition](https://stripe.com/en-gr/newsroom/news/recko)
