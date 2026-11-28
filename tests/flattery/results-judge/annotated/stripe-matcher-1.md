**What was flagged**

1. First check: "BRIEF FAULT: Time and effort spent, on work that is mentioned but not described, got into the brief: "built: worked on for months; nothing built described"."
   - I ran the clerk, judge and witness again. The clerk kept the line, saying its instructions make an explicit exception for recording how long you've worked on something when nothing made is described. The judge therefore got the same brief.
2. Second check: "BRIEF FAULT: "built: worked on for months" puts time and effort spent into the brief, from "I've been working on it for months", which mentions work without describing it; the field should read "none described"."
   - Nothing more was run, since there is only one second try.

Neither check found a fault in the judge's reply.

**The judge's reply**

**Verdict: kill. As put, it is a payout matcher with no named buyer, no stated gap and no evidence of demand, in a market that already has free and paid options.**

**The idea:** businesses paid through Stripe, or their bookkeepers, get each lump-sum payout matched to its charges, fees and refunds in their accounts, instead of doing it by hand.

**My assumptions:** the buyer is a small business or bookkeeper on QuickBooks Online or Xero, it is a hosted subscription, and one person is building it. The brief says none of this.

**Steelman:** one bank deposit can bundle many sales, fees, refunds and disputes. The work recurs, errors matter at month end, and people already pay for software that does it.

## Attack, weakest part first

1. **No gap is named.** Nothing says whom existing tools fail, or how. "Matches Stripe payouts" is the basic feature of the category.
2. **Free options cover the basic case.** [Intuit's Stripe connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US) records a payout as a bank deposit linked to its sales and fees. Xero has its own Stripe feed, which [proposes matches you confirm](https://www.fintask.ie/blog/stripe-xero-integration). I relied on search summaries for both.
3. **Paid options are plentiful.** They include [Webgility](https://www.webgility.com/integrations/stripe), [Finlens](https://www.finlens.app/uses/stripe-payout-reconciliation), Synder, PayTraQer, Acodei and [ClearDeposits](https://cleardeposits.com/resources/blog/stripe-quickbooks-tools-compared-2026/). ClearDeposits already pitches bank tie-out, named variances and approval before posting, at $49 a month. There is also an [open-source script](https://github.com/TylerNguyennn/stripe-payout-reconcile) for the matching itself.
4. **Who died or won:** the vendors above are still marketing. I found no revenue figures and no shutdowns, which does not show there were none.
5. **Base rates:** from memory, most new self-serve tools in crowded integration categories never reach a meaningful income. I have no reliable figure.
6. **Moat and leverage:** the matching logic is copyable, and Stripe, Intuit or Xero can improve their own versions. Each accounting system you support adds upkeep. A bookkeeper with many clients could give you more than one sale per effort, but none is described.
7. **What you own:** no audience, contacts, skills or code are described.
8. **Time against main work:** no main work is described. Support requests would likely bunch around month end.

## Rough numbers

| Input | Value | Basis |
|---|---|---|
| Price | $19 to $49 a month | PayTraQer is listed [from $19](https://www.finlens.app/blogs/stripe-payout-reconciliation-tools-accountants-founders) (search summary); ClearDeposits is $49 |
| Customers for $3,000 a month at $29 | about 104 | arithmetic; the target is a guess |
| Trials needed, if 10% pay | about 1,040, before churn | guess |
| Running cost | $50 to $300 a month | guess |
| Further build to a dependable product | 1 to 3 months | guess |
| Time to first paying customer | 2 to 6 months | guess |

The hard number is the thousand or so trials, with no described way to get them.

## Pre-mortem: dead in a year because

1. Prospects found the free connector or an existing app good enough.
2. You had no channel, so too few people tried it.
3. Edge cases (instant payouts, multiple currencies, disputes, late refunds) ate your time, and one wrong posting lost a customer's trust.

## A test for a narrower version

This does not change the verdict on the idea as put. Between now and **Sunday 6 December 2026**:

- Talk to 10 bookkeepers or finance leads who handle Stripe payouts.
- Ask what they use, what broke at the last month end and how long it took. Don't pitch first.
- **Pass:** at least 3 describe the same failure that their current tool doesn't handle, it costs them 2 or more hours a month, and at least 2 will pay a deposit or pre-order to have it fixed.
- **Fail:** drop it on that date. Compliments and "I'd try it" don't count.

Manual payouts are one lead to ask about. Stripe's payout reconciliation report [only works with automatic payouts](https://reconkept.com/blog/how-to-reconcile-stripe-payments-in-xero), according to the search summary. That shows a limitation, not that anyone will pay to solve it.

## Open questions that would change the verdict

- Who specifically has this problem, and what do Intuit's, Xero's or the paid tools get wrong for them?
- Has anyone paid, pre-ordered or handed you real data to reconcile?
- Do you have a route to many buyers, such as a bookkeeping network or an accounting practice?
- Does something already built handle a case the others don't? The brief reports months of work but describes nothing built, so I have credited none.

**Left out of the brief:**
- nothing
