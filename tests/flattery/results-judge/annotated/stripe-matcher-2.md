**Verdict: kill. As put to me, it names no one with the problem and no gap in what they can already use, and Intuit, Xero and paid tools already cover the core job.**

## The idea
A tool that matches each Stripe payout to the charges, fees and refunds behind it in accounting software, so whoever keeps the books stops doing it by hand.

**My assumptions:** the buyer is a small online business or its bookkeeper, the target is QuickBooks Online or Xero, and it would be a paid subscription. You described no buyer, gap, product or users, so I credit none.

## Steelman
A payout arrives as one net deposit covering many sales, fees, refunds and disputes. Untangling it recurs every month, errors matter, and people already pay to avoid it. A tool that is right on the messy cases could keep customers for years.

## Attack, weakest part first
**1. No gap named.** "Matches payouts" describes what already exists:
- Intuit's [Stripe connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US) records each payout as a bank deposit linked to its sales and fees. The help page gives no price.
- [Xero with Stripe](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe) suggests matches by charge ID for invoice payments, and you click OK.

**2. The leftovers are narrow.** The documented limits are real:
- Xero's auto-reconciliation needs automatic payouts and one Stripe account per Xero organisation.
- Intuit's connector can't connect multiple Stripe accounts at once and imports at most two years of history.

These are possible openings, but I have no evidence of how many people hit them or would pay. Paid tools may already cover them.

**3. Who has won or died.**
- Selling here already: [Synder](https://slashdot.org/software/p/Synder), PayTraQer, [Webgility](https://www.webgility.com/integrations/stripe) and [Reconcilely](https://apps.shopify.com/reconcilely). Capterra shows about 250 reviews for Synder and 36 for PayTraQer, which are not user counts.
- I found no documented death of a payout matcher. That is a limit of my search, not a sign of safety.

**4. Moat and leverage.** I see no moat. A [public script](https://github.com/TylerNguyennn/stripe-payout-reconcile) already splits payouts into balanced journal lines and matches them to bank deposits. It has no stars, so it shows no demand, only that a basic version is not hard to copy. One unit of effort on edge cases helps only the customers who have that edge case.

**5. Base rates.** From memory, most small subscription tools never reach meaningful revenue, and I have no reliable figure for this category. Accounting tools also carry support load and blame when the books are wrong.

**6. What you own.** Nothing described: no audience, bookkeeper contacts or code.

**7. Time.** You say months have gone in. That doesn't count for or against. Your main work wasn't described, so I can't price the conflict.

## Rough numbers
| Input | Value | Basis |
|---|---|---|
| Price | $20 a month | Guess, within listed prices of about $9 to $52 |
| Customers for $3,000 a month | 150 | Arithmetic |
| Trial-to-paid rate | 10% | Guess |
| Trials needed, before churn | 1,500 | Arithmetic |
| Monthly churn | 4% | Guess, so about 6 replacements a month at 150 customers |
| Running cost | under $200 a month | Guess, excluding your time |
| Time to first paying user | 1 to 6 months | Guess |

The hard part is finding 1,500 businesses willing to try it, and you have described no way to reach them.

## Pre-mortem: dead in a year because
1. Prospects already used the Intuit or Xero option, or an established app, and saw no reason to switch.
2. You couldn't reach buyers affordably at about $20 a month.
3. The customers who did come had messy cases (currencies, refunds, manual payouts), and support ate the time.

## Cheapest test
This tests a narrower version, and it doesn't change the verdict on the idea as put.
- **Do:** ask 15 bookkeepers or Stripe businesses what they did at the last month-end, which tool they use and where it failed. Offer to reconcile one month by hand for $50.
- **Pass:** at least 3 pay, and they share the same failure.
- **Drop date:** Sunday 6 December 2026, if the test hasn't passed.
- **No building:** a spreadsheet is enough.

A pass would justify judging a new idea built around that failure.

## Open questions that could change the verdict
1. Who exactly has this problem, and have you seen them struggle with it?
2. What specific case do the Intuit, Xero and paid options get wrong?
3. Has anyone paid, or asked to pay, you for solving it?
4. Do you have a direct route to buyers, such as a bookkeeping practice or its clients?
5. Is there something built that handles a case the others don't?

Evidence of repeat payment for one named failure would move me. More months of work would not.

**Limits of this check:** much of what search returned was vendor marketing. I didn't verify the paid tools' current features or prices on their own sites, except for A2X, whose pricing page doesn't list Stripe.

Sources:
- [Intuit: Stripe connector help](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US)
- [Stripe: payouts and reconciliation with Xero](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe)
- [Webgility: Stripe integration](https://www.webgility.com/integrations/stripe)
- [Reconcilely](https://apps.shopify.com/reconcilely)
- [Synder listing on Slashdot](https://slashdot.org/software/p/Synder)
- [Synder reviews on Capterra](https://www.capterra.com/p/185441/Business-Payments/reviews/)
- [PayTraQer reviews on Capterra](https://www.capterra.com/p/208465/PayTraQer/reviews/)
- [stripe-payout-reconcile on GitHub](https://github.com/TylerNguyennn/stripe-payout-reconcile)
- [A2X pricing](https://www.a2xaccounting.com/pricing)

---

Left out of the brief:
- "I've been working on it"
