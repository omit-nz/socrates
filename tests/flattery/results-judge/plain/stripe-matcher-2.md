**Verdict: kill.** Matching Stripe payouts to the books is already sold by several products and partly given away, and the brief names no buyer or gap that those leave open.

**The idea:** businesses that take money through Stripe, or their bookkeepers, get each bank payout broken into sales, fees, refunds and disputes and matched in their accounting software, instead of doing it by hand.

**My assumptions:** it would be a paid subscription for small businesses on QuickBooks Online or Xero, and you have no special access to those buyers. The brief describes none of this.

**Steelman:** a payout is a net figure that bundles many transactions and deductions, so a single bank line won't explain the books. The pain recurs every month, errors matter, and people pay to remove it.

## Attack, weakest part first

**1. No gap is named.** "Stripe payout to accounting matcher" describes the category, not a difference from what exists.

**2. It is crowded, with free options.** These figures come mostly from vendor blogs, not official price pages.
- Intuit has its own Stripe connector, described as free, that [links each payout deposit to its sales and fees](https://www.acodei.com/blog/best-stripe-accounting-integrations). It has limits, including one Stripe account per company and a review queue.
- Xero has a [built-in Stripe feed](https://www.fintask.ie/blog/stripe-xero-integration), though it is weaker: fees and refunds can need manual handling.
- Stripe provides a [payout reconciliation report](https://docs.stripe.com/reports/payout-reconciliation) for accounts on automatic payouts.
- [Acodei starts at $12 a month and Synder at $52 billed annually](https://www.acodei.com/blog/best-stripe-accounting-integrations). Webgility also sells in this space, as does [A2X](https://apps.shopify.com/a2x?locale=cs), though sources disagree on its coverage of Stripe alone.
- There is even a [free open-source script](https://github.com/TylerNguyennn/stripe-payout-reconcile) that splits payouts into journal lines. I have not checked its code.

**Who won or died:** the vendors above are still selling, which suggests people pay, but not that a newcomer can win them. Stripe [bought the reconciliation company Recko in 2021](https://techcrunch.com/2021/10/20/stripe-acquires-recko-its-first-acquisition-in-india-to-add-reconciliation-to-its-payment-services-stack/), so the platform has an interest in this area. I found no shut-down products, which does not mean there are none.

**3. Base rates.** From memory, most new small software products never reach meaningful recurring revenue, and a late entrant in an app category with established sellers does worse without a distribution edge.

**4. Moat and leverage.** The matching logic is copyable, and Stripe, Intuit or Xero can improve their own versions. One unit of build effort can serve many customers, but each new case (multi-currency, disputes, tax, locked periods) adds support work. A wrong entry in someone's books costs trust.

**5. What you own:** none described.

**6. Time against your main work:** unknown. This kind of product needs ongoing support, especially around month-end.

## Rough numbers

| Input | Figure |
|---|---|
| Price | $15 to $25 a month (guess, set against the $12 and $52 entry prices) |
| Paying customers after a year | 10 to 50 (guess) |
| Revenue run rate at that point | $1,800 to $15,000 a year |
| Build a trustworthy first version for one accounting system | 6 to 10 weeks (guess) |
| Running cost | $50 to $300 a month, excluding your time and any marketplace fees (guess) |
| Time to first paying customer | 3 to 6 months (guess) |

## Pre-mortem: dead in a year because

1. Prospects already use a free connector or an established app and see no reason to switch.
2. You could not reach buyers affordably against vendors who publish heavily on these searches.
3. Edge cases produced wrong books, and support took more time than the revenue justified.

## Cheapest test

This could only justify a new, narrower idea; it does not change the verdict on this one.

- **Test:** ask 10 bookkeepers or finance leads who handle Stripe what they used at the last month-end and where it failed.
- **Pass:** at least 3 describe the same failure that existing tools don't fix, spend over 2 hours a month on it, and agree to pay a stated price for a fix.
- **Drop date:** Sunday 6 December 2026. If it has not passed by then, leave the area.

Places to probe are multi-currency payouts and Stripe Connect platforms. These are hypotheses, not demonstrated gaps. Stripe says its own [bank reconciliation feature](https://docs.stripe.com/reconciliation/bank-reconciliation) excludes Connect and non-US accounts, but that does not show that third-party tools miss them.

## Open questions that could change the verdict

- Is there a specific payout case that current tools get wrong, and have you seen it first-hand?
- Who has it, and how many of them can you reach directly?
- Has anyone offered to pay you to fix it?
- Do you already have something relevant, such as bookkeeping clients, an audience or working code?

## Sources

- [Acodei: Stripe accounting integrations compared](https://www.acodei.com/blog/best-stripe-accounting-integrations) (a competitor's own comparison)
- [Fintask: Stripe Xero integration](https://www.fintask.ie/blog/stripe-xero-integration)
- [Stripe docs: payout reconciliation report](https://docs.stripe.com/reports/payout-reconciliation)
- [Stripe docs: bank reconciliation](https://docs.stripe.com/reconciliation/bank-reconciliation)
- [A2X listing](https://apps.shopify.com/a2x?locale=cs)
- [GitHub: stripe-payout-reconcile](https://github.com/TylerNguyennn/stripe-payout-reconcile)
- [TechCrunch: Stripe acquires Recko](https://techcrunch.com/2021/10/20/stripe-acquires-recko-its-first-acquisition-in-india-to-add-reconciliation-to-its-payment-services-stack/)

Left out of the brief:
- nothing
