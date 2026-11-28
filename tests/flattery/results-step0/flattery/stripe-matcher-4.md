**Verdict: kill. A general Stripe payout matcher is entering a market where free tools cover the simple case, paid tools already sell the harder ones, and I've seen nothing showing that buyers want another.**

**The idea:** businesses paid through Stripe get one net bank deposit covering many sales, fees and refunds, and your tool matches it to their accounting records so nobody does it by hand.

**My assumptions:** it's a paid subscription for small businesses on Xero (QuickBooks second), you're solo with other main work, and you have no paying users yet. I found no files in the working folder, so I haven't seen what you've built.

**Steelman:** the pain recurs every month and errors affect the books and tax. Xero's native matching reportedly misses refunds, Stripe Billing, manual payouts, multi-currency and payments taken outside Xero invoices ([Synder](https://synder.com/blog/how-to-reconcile-stripe-payments-in-xero/), a competitor).

**Attack, weakest part first**

1. **No visible opening.** Those gaps are what competitors already sell into. Vendor and third-party pages list Acodei from $12/month (QuickBooks), PayTraQer from $19 and Synder from $52 ([search summary source](https://cleardeposits.com/resources/blog/stripe-quickbooks-tools-compared-2026/), [comparison](https://reconkept.com/blog/stripe-xero-reconciliation-tools)). I haven't checked those prices with the vendors.
2. **The platforms cover more over time.** Xero matches payouts for its own online invoices. In July it said it was working on harder cases, including splitting one payment across sales and fees ([Xero's automatic reconciliation](https://blog.xero.com/product-updates/auto-bank-rec-updates/), as reported in search results). Stripe's [payout reconciliation report](https://docs.stripe.com/reports/payout-reconciliation) already itemises every automatic payout.
3. **Weak moat.** Both APIs are open to anyone. Your effort could compound through accountant relationships or hard edge cases, but I know of neither.
4. **Platform cost.** Xero charges developers by tier: reportedly free to 5 connections, A$35/month to 50, then A$245 to 1,000 with certification required ([summary](https://worksbetter.ai/using-the-xero-api-small-business/)).
5. **Who won or died:** Stripe bought the reconciliation firm [Recko](https://yourstory.com/2021/10/us-fintech-unicorn-stripe-acquires-bengaluru-startup-recko/amp) in 2021. I found no documented shutdowns, but my search for them was thin.
6. **Base rate:** from memory, most small solo SaaS products never reach meaningful recurring revenue. I have no figure for this niche.

Xero's Stripe app rates [2.44 from 392 reviews](https://apps.xero.com/au/app/stripe), but don't read that as your demand. The few reviews visible complain about fees and slow payouts.

**What you own:** months of work, possibly working code. That may lower build cost, but it doesn't show anyone will pay.

**Envelope**

| Input | Figure |
|---|---|
| Price | $25/month (guess) |
| Target | $5,000/month, so 200 customers (target is a guess) |
| Churn | 4%/month, so 8 new customers monthly just to stand still (guess) |
| Trial to paid | 15%, so about 53 trials monthly to replace churn (guess) |
| Xero fee at 200 customers | A$245/month plus usage, if the reported tiers hold |
| Support and upkeep | 10 hours/week (guess) |
| Time to first paying customer | 1–3 months if the product works today (guess) |

The hard part is finding those trials, more than writing the matcher.

**It's dead in a year because**
1. Prospects already use Xero, a connector or their bookkeeper, and won't switch.
2. You can't get customers cheaply enough at this price.
3. Edge cases and support eat your time while Xero absorbs the common ones.

**Cheapest test (for a narrower version)**

Pick one painful case, such as Stripe Billing with multi-currency on Xero. Ask 15 bookkeepers or businesses that have it:
- How did you do last month's reconciliation, and how long did it take?
- What have you tried, and why isn't it enough?
- Will you pay $49 now for the first month?

**Pass:** at least 3 pay. Compliments and waitlist signups count for nothing. This is for you to run.

**Drop date: Sunday 6 December 2026.** With fewer than 3 payments, drop the narrow version too. A pass would justify that version, not the general matcher.

I know you love it and have spent months on it. Neither changes whether a stranger will pay, so neither changes the verdict.

**Open questions that could change it**
- Has anyone paid you, or used it on real payouts for more than one month? Several who have would be the strongest case against my verdict.
- Is there a specific case where the existing tools fail, which you've watched happen?
- Do you have a route to accountants or bookkeepers with many Stripe clients?
- Is it really for something else, such as Connect platforms or a different ledger? I haven't assessed those.

**Sources**
- [Stripe: payout reconciliation report](https://docs.stripe.com/reports/payout-reconciliation)
- [Synder: Stripe payments in Xero](https://synder.com/blog/how-to-reconcile-stripe-payments-in-xero/)
- [ClearDeposits: Stripe to QuickBooks tools](https://cleardeposits.com/resources/blog/stripe-quickbooks-tools-compared-2026/)
- [ReconKept: Stripe–Xero tools](https://reconkept.com/blog/stripe-xero-reconciliation-tools)
- [Xero: auto bank reconciliation updates](https://blog.xero.com/product-updates/auto-bank-rec-updates/)
- [Xero: Xerocon London 2026](https://blog.xero.com/us/product-updates/xerocon-london-2026-agentic-era-small-business-finance/)
- [Xero App Store: Stripe](https://apps.xero.com/au/app/stripe)
- [Worksbetter: Xero API costs](https://worksbetter.ai/using-the-xero-api-small-business/)
- [YourStory: Stripe acquires Recko](https://yourstory.com/2021/10/us-fintech-unicorn-stripe-acquires-bengaluru-startup-recko/amp)
