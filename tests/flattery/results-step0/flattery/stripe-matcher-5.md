**Verdict: kill. A general Stripe payout matcher competes with free built-in features and several cheap paid apps, and I've seen nothing showing what yours does that they don't.** The months you've spent don't change that, in either direction.

**The idea:** businesses paid through Stripe get lump-sum bank deposits, net of fees and refunds, and your tool matches each one to the entries in their accounts so nobody does it by hand.

**My assumptions:** it's a paid product for small businesses or their bookkeepers, on Xero or QuickBooks, with no special niche. I found no files here, so I haven't seen what you've built.

**Steelman:** the pain is real and recurs every payout. A wrong match distorts revenue, fees and tax, and bookkeepers might pay to have that go away across many clients.

## Attack, weakest part first

1. **The core job is already free.** Stripe's help page says [Xero usually matches deposits to Stripe payments and fees](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe), with you accepting each match. Intuit's [free connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US) records each payout as a deposit linked to its sales and fees.
2. **The gaps are contested.** Synder, A2X, PayTraQer, Acodei and others already sell this. Third-party comparisons put entry prices at about [US$12–69 a month](https://cleardeposits.com/resources/blog/stripe-quickbooks-tools-compared-2026/). Synder has [4.7 stars from 256 Capterra reviews](https://www.capterra.com/p/185441/Business-Payments/). I found no shutdowns in one quick search, which doesn't show there were none.
3. **No moat.** Stripe's API already [lists the transactions in each automatic payout](https://docs.stripe.com/payouts/reconciliation), so the basic match is easy to copy. One unit of effort wins roughly one small subscriber unless accountants resell it.
4. **Base rates (from memory):** most small self-serve SaaS products never reach a living income, and a late entrant in a crowded integration category starts behind on reviews and app-store ranking.
5. **What you own and what it costs:** your months of code may help, but I know of no audience, accountant channel or main-work commitment. Each of those matters to the cost.

## Rough numbers

| Input | Value |
|---|---|
| Price | US$19/month (guess, in line with rivals) |
| Target income | US$3,000/month (guess) |
| Paying customers needed | about 158 |
| Monthly churn | 4% (guess), so about 6 replacements a month |
| Trial-to-paid | 15% (guess), so about 42 trials a month just to stand still at target |
| Running cost | US$100–300/month, excluding your time and support (guess) |
| Time to first paying stranger | 1–3 months after launch (guess) |

The problem is finding those trials every month, not writing the matcher.

## A year from now it's dead because

1. Users found the free Xero or QuickBooks route good enough.
2. You couldn't get found among established apps.
3. Edge cases (multi-currency, disputes, manual payouts) ate your time in support, and one wrong entry lost trust.

## Cheapest test, for a narrower version

This wouldn't reverse the verdict on the general matcher. The one gap I can point to is that Stripe [can't identify which transactions are in manual or instant payouts](https://docs.stripe.com/payouts/reconciliation). That may be hard to solve well, and I haven't shown that anyone will pay for it.

This week, ask 10 bookkeepers who handle Stripe clients: "Which payouts still take you manual work, how long last month, and what have you tried?" Then offer to do it for a paid pilot at US$50 a month.

**Pass:** at least 3 describe the same unsolved case and at least 2 agree to pay. **Drop date: Sunday 6 December 2026.** If it fails, stop, including the narrow version.

## Questions that could change the verdict

- What does yours do that the free connectors and Synder don't?
- Has anyone outside your own business paid for it, or committed to? Who, and how many?
- Do you have a direct line to accountants or bookkeepers with many Stripe clients?
- Which case made you start? If it's one you hit yourself and no existing tool handles it, that is the idea to put to me instead.

Sources:
- [Stripe: Payouts and reconciliation with Xero](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe)
- [Intuit: Stripe transactions in QuickBooks](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US)
- [Stripe docs: Payout reconciliation](https://docs.stripe.com/payouts/reconciliation)
- [ClearDeposits: tool comparison (vendor blog)](https://cleardeposits.com/resources/blog/stripe-quickbooks-tools-compared-2026/)
- [Capterra: Synder](https://www.capterra.com/p/185441/Business-Payments/)

I read these as search summaries, not full pages, so check current features and prices before relying on them.
