**Verdict: kill.** A general Stripe-to-accounting matcher is already sold by several products, and the basic version is free. I found nothing that gives yours an opening.

**The idea:** businesses paid through Stripe get one net bank deposit covering many charges, fees and refunds; your tool would break it apart and match it in their accounting system, replacing manual work.

**My assumptions:** you'd sell it as a monthly subscription to small businesses, Xero first (guessed from your .nz address), built by you alone. The working directory is empty, so I know of no code, customers or contacts that would help.

**Steelman:** the pain is real and recurs every payout. It grows with volume and gets worse with refunds and multiple currencies. The output can be checked to the cent, and someone who closes books monthly has a reason to keep paying.

## Attack, weakest part first

1. **No gap as stated.** Xero has a free Stripe feed, and [Stripe says](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe?locale=en-GB) Xero can auto-match payouts to Xero invoices. That needs automatic payouts and one Xero organisation per Stripe account. QuickBooks has [Intuit's free connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US).
2. **The leftovers are contested too.** The free route [reportedly struggles](https://synetra.com.au/guides/xero-stripe-integration) with invoices raised outside Xero, fee coding, refunds against invoices, part payments and currency differences. Synder, Amaka and Reconkept already sell into this ([comparison](https://reconkept.com/blog/stripe-xero-reconciliation-tools), written by one of them), and [Reconcile.ly](https://apps.xero.com/nz/app/reconcilely/reviews) covers Shopify users.
3. **The platform is moving.** Xero has been rolling out [automatic bank reconciliation](https://blog.xero.com/product-updates/automatic-bank-reconciliation-jax-beta/). I found nothing saying it splits Stripe payouts, but it's the direction of travel.
4. **No moat.** Both APIs are open to anyone. Effort goes into edge cases and support, and each accounting system is another integration. Accountants who bring many clients could be leverage, if you can reach them.
5. **Track record and base rates.** The products above are still selling. I found no shut-down examples, which doesn't mean there are none. From memory, most solo small-SaaS products never earn a living income; I have no reliable figure.
6. **Time:** it competes with your main work, and month-end support can't wait.

## Rough numbers

| Input | Figure |
|---|---|
| Price | US$20/month (guess; listed rivals run about US$12–52 to start) |
| Customers after year one | 50 (guess, and I think optimistic) |
| Revenue at that point | about US$1,000/month |
| Build to something trustworthy | 2–3 months full-time (guess) |
| Support | 5–10 hours/week (guess) |
| Xero API fee | [A$35/month up to 50 connections, then A$245](https://developer.xero.com/pricing), with certification |
| First paying customer | 3–6 months (guess) |

## Dead in a year, most likely because

1. Prospects were content with the free feed, their current app or their bookkeeper.
2. You couldn't reach buyers more cheaply than established rivals with App Store listings and content.
3. Refunds, disputes and currency cases ate your time, and one wrong posting lost trust.

## Cheapest test

This is for a narrower idea: **multi-currency Stripe businesses on Xero that invoice outside Xero**. It doesn't change the verdict on yours.

By **6 December**, ask 10 bookkeepers or affected businesses:
- What did last month's Stripe reconciliation take?
- What have you tried?
- Will you pay NZ$50 now, refundable, for a fix?

**Pass:** at least 3 report more than 2 hours a month, say existing tools failed for a specific shared reason, and commit to paying. Otherwise **drop it on 7 December**.

## What would change the verdict

- Do you have direct access to accountants or bookkeepers with many Stripe clients?
- Have you hit a specific failure yourself that Synder and the others don't handle?
- Is this for your own books or one client? Then it isn't a product bet: try the free feed or a paid app first.
- Did you mean an accounting system other than Xero or QuickBooks, where there may be less competition? I didn't check others.

**Sources** (mostly search summaries; many are vendor pages):
- [Stripe help: payouts and reconciliation with Xero](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe?locale=en-GB)
- [Intuit: Stripe transactions in QuickBooks](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US)
- [Synetra: Xero and Stripe, what breaks](https://synetra.com.au/guides/xero-stripe-integration)
- [Reconkept: tool comparison](https://reconkept.com/blog/stripe-xero-reconciliation-tools)
- [Xero App Store: Reconcile.ly reviews](https://apps.xero.com/nz/app/reconcilely/reviews)
- [Xero blog: automatic bank reconciliation](https://blog.xero.com/product-updates/automatic-bank-reconciliation-jax-beta/)
- [Xero developer pricing](https://developer.xero.com/pricing)
