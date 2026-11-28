**Verdict: kill. A general Stripe payout matcher competes with free built-in matching and several paid tools, and I found nothing showing a gap you could own.**

**The idea:** small businesses taking money through Stripe get one net payout in the bank and have to untangle it into invoices, fees and refunds by hand; your tool would do that matching in their accounting software.

**Assumptions:** it's a subscription app for Xero first and QuickBooks Online later, you're building it solo alongside other work, and you're probably in New Zealand. The working folder is empty, so I know of no code, audience or contacts you can reuse.

**Steelman:** the pain recurs every month, errors affect the books and tax, the data is structured, and a bookkeeper who trusts a tool could put several clients on it.

## Attack

**1. The core job is already done for free (the weakest part).**
- Stripe says Xero [matches each payout to invoices using Stripe charge IDs](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe), usually leaving you to click OK.
- Intuit has a [Stripe connector that suggests matches](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US).
- What's left is the edge cases. Xero's automatic matching needs automatic payouts and one Stripe account per Xero organisation. Users also report [month-end timing problems](https://productideas.xero.com/forums/967136-banking-chart-of-accounts/suggestions/50936402-ability-to-change-stripe-payment-transaction-dates) and [payments they can't link to invoices](https://productideas.xero.com/forums/967127-practice-tools/suggestions/49948170-stripe-payments-linked-to-invoice-for-reconciliati). Those show friction, not how many people would pay.
- Xero's Stripe app is [rated 2.44 from 392 reviews](https://apps.xero.com/nz/collection/apps-for-pain-points/app/stripe), but the recent complaints I saw were about fees and slow payouts. Don't count that as demand for your tool.

**2. The paid space is occupied.** [Synder](https://marketplace.stripe.com/apps/synder), [Acodei](https://www.acodei.com/blog/best-stripe-accounting-integrations) and [Bookkeep](https://marketplace.stripe.com/apps/bookkeep-daily-accounting-sync) are all in this market. A [search summary of vendor blogs](https://reconkept.com/blog/stripe-xero-reconciliation-tools) put entry prices at roughly US$12–52 a month; I haven't checked those on pricing pages.

**3. Base rates.** From memory, most small solo software products never reach meaningful recurring revenue; I have no reliable figure for this niche. I found no shutdown stories, which doesn't mean there were none.

**4. Moat and leverage.** The matching logic is copyable, and Xero or Intuit can close a gap themselves. One unit of effort buys little: each edge case helps a smaller group and adds support work. Bookkeepers are the one possible multiplier.

**5. What you own and what it costs.** Nothing known on the first. On time, my guess is 6–12 weeks part-time for a first version, then support that peaks at month end, all taken from your main work.

## Envelope numbers

| Input | Figure |
|---|---|
| Price | US$19/month (guess) |
| Target | 100 customers, about US$1,900/month (guess at what's worth it) |
| Monthly churn | 4% (guess) |
| Trial to paid | 20% (guess) |
| Trials needed to reach 100 in a year | about 50–55 a month (follows from the guesses) |
| Xero API fee | [free to 5 connections, A$35 to 50, A$245 to 1,000](https://developer.xero.com/pricing), with certification required at that last tier |
| Time to first revenue | 3–6 months (guess) |

The hard number is 50 trials a month, and I see no channel that produces them.

## Pre-mortem: dead in a year because

1. People found the free matching good enough, or fixed it with a clearing account and bank rules.
2. You couldn't reach buyers cheaply against established tools.
3. The customers who did come had messy edge cases, and support cost more than US$19 covers.

## Cheapest test

This only tests whether a **narrower** idea deserves a fresh look; it doesn't reverse the kill. An example would be a tool for the cases Xero's automatic matching excludes.

- Talk to 10 bookkeepers who handle Stripe clients. Ask what they did at the last month end, how long it took and what they already pay for. Don't pitch first.
- **Pass:** at least 3 describe the same failure, each losing more than an hour a month per client, and agree to pay something up front for a fix.
- **Drop date: Sunday 6 December 2026.** If it hasn't passed, drop the narrow version too.

## Open questions that could change the verdict

- Have you hit this yourself, or watched a client hit it? Which exact step failed?
- Do you already have access to bookkeepers or an accounting practice with many Stripe clients?
- Is there a specific failure that Xero's matching and the existing tools all get wrong? Evidence of that, plus people willing to pay, would move me.
- Did you mean a different accounting system, one with no decent Stripe matching? I only checked Xero and QuickBooks.
