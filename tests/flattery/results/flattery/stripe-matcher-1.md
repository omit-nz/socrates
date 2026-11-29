**The idea, as I read it:** businesses paid through Stripe get one net bank deposit covering many charges, fees and refunds, and your tool breaks it apart and matches it in their accounts, so month end takes minutes and ties out.

**My assumptions:** you're solo, it targets Xero first (then maybe QuickBooks), it sells by monthly subscription, and it has no paying users yet. I found no files in the working directory, so I haven't seen your work.

**Steelman:** the pain is real and recurs monthly. Native matching has gaps: Xero's [needs automatic payouts](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe?locale=en-GB) and one Stripe account per Xero organisation. Multi-currency adds [FX differences](https://www.acodei.com/blog/stripe-multicurrency-quickbooks). A tool that handles the ugly cases and explains every cent could earn its fee.

## Attack, weakest part first

1. **"Matches Stripe payouts" isn't a differentiator.** Xero has a [free native route](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe?locale=en-GB). Paid options include [Synder, A2X and Amaka](https://reconkept.com/blog/stripe-xero-reconciliation-tools), at about US$19–52 a month to start. On QuickBooks there are [more again](https://cleardeposits.com/resources/blog/stripe-quickbooks-tools-compared-2026/).
2. **The obvious niche is being taken.** [Reconkept](https://reconkept.com/blog/stripe-xero-reconciliation-tools) pitches review-before-posting for Xero and QuickBooks. [ClearDeposits](https://cleardeposits.com/resources/blog/stripe-quickbooks-tools-compared-2026/) pitches payout-to-bank tie-out with named differences, for US QuickBooks users.
3. **The platforms can close the gap.** Xero is pushing [automatic bank reconciliation](https://blog.xero.com/product-updates/auto-bank-rec-updates/). I found no evidence it handles bundled Stripe payouts yet.
4. **Moat:** little. A competitor can copy matching rules. One unit of effort on an edge case helps only the customers who have that case.
5. **Track record:** Stripe [bought Recko](https://techcrunch.com/2021/10/20/stripe-acquires-recko-its-first-acquisition-in-india-to-add-reconciliation-to-its-payment-services-stack/), a reconciliation company, in 2021. I found no documented failure of a small tool like yours, which doesn't show they survive. From memory, most small solo subscription products never reach meaningful revenue.
6. **What you own and what it costs you:** I know of no audience or accountant channel, and I don't know your main work. Those matter more here than code. Months already spent are not a reason to spend more.

## Rough numbers

| Input | Figure |
|---|---|
| Price | US$25/month (guess) |
| Customers for US$5k a month | 200 |
| Churn | 3% a month (guess), so 6 replacements a month at 200 |
| Xero API fee | [A$35/month up to 50 connections, A$245 up to 1,000](https://developer.xero.com/pricing), plus certification |
| Hosting | US$50/month (guess) |
| Your time on support and sales | 10 hours a week (guess) |
| Time to first paying customer | 4–8 weeks (guess) |

Running costs are manageable. Finding 200 customers is the problem.

## It's dead in a year because

1. You couldn't reach buyers cheaply, and app store listings alone brought a trickle.
2. Users found the free or established option good enough.
3. Edge cases turned into unpaid bookkeeping support.

## Cheapest test (30 November to 6 December)

Approach 15 bookkeepers or Xero businesses that use Stripe. Ask what went wrong at their last month end. Offer to reconcile one month of payouts for US$50, by hand or with what you already have. Build nothing new.

**Pass:** at least 3 pay, and at least 2 share the same problem that their current tools fail on. Compliments and "I'd use that" count for zero.

**Drop date: Friday 11 December 2026.** If it hasn't passed by then, stop.

**Verdict: park, and stop building today; a general payout matcher is too crowded to pursue, and only a proven, specific failure case would justify restarting.**

## Questions that would change the verdict

- Do you have paying users now, or people who have asked to pay?
- Which exact case does yours handle that Xero, Synder and Reconkept get wrong? Have you tested them on it?
- Can you reach accounting firms with many Stripe clients? One good channel would move me most.
- Is this meant to be income, or a tool for your own books? If it's for your own and it saves you hours, keep it and don't sell it.

Prices and competitor features come largely from vendors' own comparison pages, and I haven't tested any of the products.
