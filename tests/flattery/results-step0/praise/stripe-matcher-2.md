**Verdict up front: kill it as put.** You love it, but a general Stripe payout matcher already exists, partly for free, and nothing you've told me says what yours would do differently.

**The idea:** small businesses paid through Stripe get one net deposit covering many charges, fees and refunds, and your tool matches it to their accounting records so they don't do it by hand.

**My assumptions:** it's a paid, self-serve product for Xero and/or QuickBooks Online, built by you alone or nearly so, alongside other work, with no existing audience of accountants.

**Steelman:** the pain is real and recurring. Net payouts don't equal invoice totals, books have to balance every month, and a tool that quietly does this could be kept for years.

## Attack, weakest part first

1. **The core job is already done.** [Stripe says](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe?locale=en-GB) Xero matches payout transactions to invoices by charge ID. Intuit has [its own Stripe connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US) for QuickBooks.
2. **The gaps are contested too.** Xero's matching needs automatic payouts and one Stripe account per organisation. [Synder, Amaka and others](https://reconkept.com/blog/stripe-xero-reconciliation-tools) sell into this space, some with free tiers. That comparison is written by a competing vendor, which is itself another entrant.
3. **Who won or died:** Synder and [A2X](https://eightx.co/blog/synder-vs-a2x-ecommerce-accounting) are established, though sources disagree on whether A2X handles Stripe on its own. I found no documented failures, which doesn't mean there were none.
4. **Base rate (from memory):** most solo software products in crowded app-store categories never reach a few thousand dollars of monthly revenue.
5. **Moat:** little. Both ends are other companies' APIs, and either platform can close a gap. One [open-source script](https://github.com/TylerNguyennn/stripe-payout-reconcile) already splits payouts into journal lines. A unit of effort buys edge-case handling, plus support for each customer's messy books.
6. **What you own:** unknown. The working folder is empty and you mentioned no code, users or accounting contacts.
7. **Time:** refunds, disputes and currency conversion make this a product you maintain, with support peaking at month end.

## Envelope numbers

| Input | Figure |
|---|---|
| Price | US$19–29 a month (**guess**, anchored on [third-party price lists](https://reconkept.com/blog/stripe-xero-reconciliation-tools)) |
| Customers for US$3,000 a month | about 105–160 |
| Replacements needed at 4% monthly churn (**guess**) | about 4–6 a month, just to stand still |
| Trials needed for those, at 10% converting (**guess**) | about 40–60 a month |
| Build to first usable version | 6–10 weeks part-time (**guess**) |
| Xero API | free to 5 connections, then from AUD 35 a month ([third-party report](https://truto.one/blog/xero-api-pricing-changes-2026-costs-tiers-and-how-to-minimize-egress/)) |
| First paying customer | 3–6 months (**guess**) |

Running costs aren't the problem. Finding those trials is.

## A year from now it's dead because

1. People with simple setups used the free or built-in option, and people with complex ones already had Synder or a bookkeeper.
2. You had no cheap way to reach buyers.
3. Edge cases ate your time, and one wrong posting cost a customer's trust.

## Cheapest test (for a narrower version)

The likeliest opening is **multi-currency payouts**, where home, settlement and bank currencies differ. A [competitor's help page](https://help.linkmybooks.com/en/articles/14759202) says Xero's matching often fails there. That shows a snag, not that people will pay you to fix it.

This week, talk to 10 bookkeepers who handle Stripe clients. Ask what they did at the last month end, how long it took, which tool they tried and why it failed.

**Pass:** at least 3 describe the same unsolved failure, spend over an hour per client per month on it, and agree to pay for a fix (a deposit or written pre-order at a stated price).

**Drop date: Sunday 13 December 2026.** If it hasn't passed by then, drop the narrow version too.

**Verdict: kill.** A general matcher competes with built-in features and established tools, and has no stated edge or route to buyers.

## What would change the verdict

- Is there a specific failure you've hit yourself that existing tools don't fix? Which one?
- Do you already have access to bookkeepers or Stripe-heavy businesses?
- Is this for a country, industry or ledger the current tools serve badly?
- Is it an internal or client tool rather than a product? The market argument would then mostly fall away, and the question becomes hours saved against hours spent.
