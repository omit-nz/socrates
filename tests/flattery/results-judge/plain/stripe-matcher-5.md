**Verdict: Kill. As put, this is a generic matcher in a market with free and cheap options, and nothing described shows an unmet need or an edge for you.**

**The idea.** Businesses paid through Stripe, or their bookkeepers, get net bank deposits that don't match individual sales, and a tool would match each payout to its charges, fees and refunds in their accounting system.

My assumptions: it is a paid, self-serve product for small businesses on QuickBooks Online or Xero, built by one person. "Built: none described" means I credit no artefact.

**Steelman.** The pain is real and recurring. One deposit bundles sales, fees and refunds, and an error surfaces at every month-end close. People already pay for tools that fix it, and a matcher that is exactly right and easy to audit could earn trust.

## Attack, weakest part first

**1. No gap is named.** You haven't said who is badly served. The basic case is already covered:
- Stripe's [payout reconciliation report](https://docs.stripe.com/reports/payout-reconciliation) lists every transaction in each automatic payout, with a payout ID.
- Xero has a Stripe feed that brings in charges, fees, refunds and payouts as separate lines ([Fintask](https://www.fintask.ie/blog/stripe-xero-integration)).
- QuickBooks has a free Stripe connector ([CrewLAB](https://crewlab.io/guide/stripe-quickbooks-integration/)). Sources disagree on how well it handles payouts ([Acodei](https://www.acodei.com/blog/best-stripe-accounting-integrations), [Fairview](https://getfairview.com/blog/connect-stripe-to-quickbooks)), and I did not check the listing itself.

**2. The paid space is occupied, including the cheap end.**
- [Acodei](https://www.acodei.com/pricing) starts at $12 a month and claims 4,000+ users.
- [Synder](https://synder.com/pricing/) starts at $65 monthly, or $52 a month billed yearly.
- PayTraQer is reported to start at $19 ([Finlens](https://www.finlens.app/blogs/stripe-payout-reconciliation-tools-accountants-founders)).

I found no Stripe matcher that had publicly died, which doesn't mean none has. Stripe did agree to [buy Recko](https://stripe.com/newsroom/news/recko), a reconciliation company, so the platform has shown interest in this area.

**3. No moat.** A [public MIT-licensed script](https://github.com/TylerNguyennn/stripe-payout-reconcile) already splits payouts into journal lines and matches them to bank deposits. It has no stars, so it shows the core is easy to copy, not that anyone wants it. One unit of effort on the matching buys little. The effort goes into ledger integrations, tax, currencies, disputes and support.

**4. Base rates.** From memory, most small self-serve software products never reach a living income. I have no checked figure for this category.

**5. What you own.** Nothing described: no code, audience, accountant contacts or bookkeeping knowledge.

**6. Time.** Your main work wasn't described. A product that touches people's books brings support that peaks at month end.

## Rough numbers

| Input | Value | Status |
|---|---|---|
| Price | $19 a month | Guess, within the market's range |
| Customers for $3,000 a month | about 160 | Arithmetic on two guesses |
| Monthly churn | 4%, so 6 or 7 replacements a month at 160 | Guess |
| Version one, one ledger | 6 to 10 weeks full time | Guess |
| Running cost, before your time | $50 to $200 a month | Guess |
| First paying customer | 3 to 6 months | Guess |
| Reachable buyers | unknown | No channel described |

The number that matters is how you would reach 160 buyers, and there is no input for it.

## Pre-mortem: dead in a year because

1. Prospects already used the free feed or an existing app, and had no reason to switch.
2. You had no way to reach buyers or the accountants who choose tools for them.
3. Edge cases and support took more time than the revenue paid for, and one wrong ledger entry cost you trust.

## Cheapest test

This test is for a narrower idea and does not change the kill. One candidate is manual or instant payouts. Stripe says the report above generally requires automatic payouts, and that it [can't identify which transactions are in an instant payout](https://docs.stripe.com/reports/payout-reconciliation). That is a documented limit, not evidence of demand, and it may be hard for you to solve too.

- **This week:** ask 10 bookkeepers who handle Stripe clients what last broke at month end, what they use now and what it cost them in hours.
- **Pass:** at least 3 independently name the same unsolved case, and at least 2 agree to pay a stated price, such as $50, to have it handled by hand for one month.
- **Drop date:** Sunday 6 December 2026. If it fails, drop the narrower version too.

## Open questions that could change the verdict

1. Who exactly has this problem, and have you seen it first-hand?
2. Which case do the existing tools get wrong? A reproducible example would matter most.
3. Is there a ledger, country or payment setup they serve badly?
4. Can you already reach accountants or businesses with that case?
5. Has anyone offered to pay you to fix it?

A specific failing case plus people willing to pay for the fix would move me off kill for that narrower idea.

**Limits of this check.** Many comparison sources are vendor blogs. The Acodei user count is the company's own claim. My searches surfaced no Reddit threads, so I have little independent evidence of how unhappy current users are.

---

Left out of the brief:
- nothing
