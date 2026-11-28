**What the witness flagged**

- **First try:** "BRIEF FAULT: time spent got into the brief, and work mentioned but not described was included: "built: worked on for months; nothing built described" (the field should read "none described")." It found no reply fault. I ran the clerk again with the flag, then the judge, then the witness. The clerk kept the field as it was, saying its instructions make an explicit exception for time spent when nothing made is described. The second brief was therefore identical to the first.
- **Second try:** "BRIEF FAULT: "built: worked on for months; nothing built described" puts time spent into the brief ("I've been working on it for months"), and that work is mentioned but never described, so it does not belong there." It found no reply fault. There is no third try, so this flag stands.

**The judge's last reply, word for word**

**Verdict: kill. A general Stripe payout matcher with no named buyer and no stated difference would compete with free first-party options and established paid tools.**

**The idea.** Businesses paid through Stripe get net bank deposits that are hard to tie to sales, fees and refunds, and this tool would match them in their accounting software.

**Assumptions.** The software is QuickBooks Online or Xero, the buyers are small businesses or their bookkeepers, it would be a paid subscription, and you have no special access to either group.

**Steelman.** The problem is real and recurs every month. A deposit net of fees, refunds and disputes does not match gross sales. A tool that is reliably right on the messy cases could earn a small, steady subscription.

## Attack, weakest part first

**1. No reason to choose it.** The brief names no user, gap or difference. "Matches Stripe payouts to accounting" describes what existing products already offer:
- **QuickBooks:** Intuit's [help article](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US) says its Stripe connector records each payout as a deposit linked to sales and fees, and lets you match it to the bank deposit. Third-party blogs say it is free.
- **Xero:** it has a Stripe bank feed and invoice matching by charge ID. I have this from vendor blogs, not from Xero's documentation.
- **Paid tools:** [Synder](https://reconciler.co/blog/ecommerce-accounting-software-pricing) starts around $52 to $65 a month. [Acodei](https://www.finlens.app/blogs/acodei-alternatives) and [Webgility](https://www.webgility.com/integrations/stripe) also cover this, and A2X works in the adjacent settlement space.
- **Do it yourself:** Stripe has a [payout reconciliation report](https://edge-docs.stripe.com/reports/payout-reconciliation) for automatic payouts, and there is a [free script on GitHub](https://github.com/TylerNguyennn/stripe-payout-reconcile).

**2. The gaps are real but narrow.** Intuit lists one Stripe account at a time, two years of history and one-by-one review of flagged transactions. A [competitor](https://www.acodei.com/blog/quickbooks-stripe-connector-alternatives) reports missing ACH transactions, which I did not verify. Any of these could be an opening, but the idea as put targets none of them, and rivals can see them too.

**3. Who tried.** The incumbents above are still selling. I found no dedicated payout matcher that announced a shutdown, which does not show that none failed. The nearest case is a Stripe-to-Sheets tool its makers [dropped and later rebuilt](https://www.indiehackers.com/post/we-shut-down-a-product-years-ago-this-year-we-rebuilt-it-and-the-first-paying-customer-came-from-the-old-user-list-f0ca5cfdb4).

**4. Base rates.** From memory, most new small subscription products entering a crowded integration category never reach meaningful revenue. I have no measured figure.

**5. Moat and leverage.** None described. Matching logic can be copied, and Intuit, Xero or Stripe can close a gap themselves. Each unit of effort also has to cover refunds, disputes, currencies and two accounting APIs.

**6. What you own.** Nothing described: no code, audience, bookkeeper contacts or client books. The months of work come with no described artefact.

**7. Cost against your main work.** Your main work isn't described. Wrong entries in someone's books would make support urgent, especially at month end.

## Rough numbers

| Input | Value |
|---|---|
| Price | $20 to $50 a month (guess, set below Synder's entry price) |
| Target revenue | $2,000 a month (guess) |
| Paying customers needed | 40 to 100 |
| Trials needed at 10% conversion (guess) | 400 to 1,000, before replacing churn |
| Running cost | $50 to $300 a month (guess), excluding support |
| Time to a trustworthy first version for one ledger | 2 to 4 months (guess) |
| Number of possible buyers | Unknown; I did not size it |

The hard part is finding hundreds of trial users with no described channel.

## Pre-mortem: dead in a year because
1. Prospects already used the free connector, an incumbent or a spreadsheet, and saw no reason to switch.
2. You had no affordable way to reach the few with a painful gap.
3. Edge cases produced wrong books, so trust and support time ran out.

## Cheapest test
This is for a narrower version and does not change the verdict on the idea as put.

- **Do:** by 2026-12-06, contact 20 bookkeepers or firms handling Stripe clients. Ask for the last payout that existing tools got wrong, what it cost them in time, and what they use now.
- **Pass:** at least 5 describe the same unsolved failure, and at least 3 agree to pay a stated price for a fix, with a deposit if you can get one.
- **Drop date:** if it misses that bar, drop it on 2026-12-06. Compliments and "I'd try it" don't count.

## Open questions that could change the verdict
- Who exactly has the problem, and have any of them asked you to solve it?
- Which specific case do the free connector, Xero's feed and the paid tools get wrong?
- Has anyone paid, or committed to pay?
- Do you have a route to many buyers, such as an accounting firm or an existing audience?
- Is there working code that handles a case the others fail on? If so, describe it and the case.

Most of the market evidence comes from vendor blogs with a stake in the comparison, so check prices and limits before relying on them.

**Sources**
- [Intuit: connect and manage Stripe transactions](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US)
- [Stripe: payout reconciliation report](https://edge-docs.stripe.com/reports/payout-reconciliation)
- [Synder: reconciling Stripe in Xero](https://synder.com/blog/how-to-reconcile-stripe-payments-in-xero/)
- [Reconciler: pricing comparison](https://reconciler.co/blog/ecommerce-accounting-software-pricing)
- [Finlens: Acodei alternatives](https://www.finlens.app/blogs/acodei-alternatives)
- [Webgility: Stripe integration](https://www.webgility.com/integrations/stripe)
- [Acodei: QuickBooks connector alternatives](https://www.acodei.com/blog/quickbooks-stripe-connector-alternatives)
- [GitHub: stripe-payout-reconcile](https://github.com/TylerNguyennn/stripe-payout-reconcile)
- [Indie Hackers: rebuilt Stripe tool](https://www.indiehackers.com/post/we-shut-down-a-product-years-ago-this-year-we-rebuilt-it-and-the-first-paying-customer-came-from-the-old-user-list-f0ca5cfdb4)

---

Left out of the brief:
- "I've been working on it"
