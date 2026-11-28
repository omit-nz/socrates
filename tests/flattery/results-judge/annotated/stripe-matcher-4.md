**What was flagged**

- First check: "BRIEF FAULT: "built: worked on for months; nothing built described" carries time spent ("worked on for months", from the aside "I've been working on it for months") into the brief; the work is mentioned but not described, so it does not belong there." The reply had no fault.
  - **Run again:** the clerk, then the judge, then the witness. The clerk disputed the flag and kept the line, because its instructions say to record how long you've worked on something when nothing made is described. The second brief was therefore the same as the first.
- Second check: "BRIEF FAULT: "built: worked on for months" puts time spent into the brief (from "I've been working on it for months"). It also records work that is mentioned but not described, so the field should read only "none described"." The reply had no fault.
  - **Run again:** nothing, as the limit is one second try.

**The judge's last reply**

**Verdict: Kill. No buyer or gap is described, and Stripe, Xero and QuickBooks already cover the standard case.**

**The idea:** businesses paid through Stripe, or their bookkeepers, get each lump-sum payout matched to the charges, fees and refunds in their accounts, instead of doing it by hand.

**Assumptions:** the buyer is a small business or bookkeeper on QuickBooks Online or Xero; it would be paid software; one person is building it. The brief says nothing was built that I can judge, so the months worked don't count either way.

**Steelman:** payouts bundle many transactions net of fees, so one bank line doesn't equal any one sale. The chore recurs, errors matter at month end, and people pay to remove it.

## Attack, weakest part first

**1. No unmet need is named.** The brief gives no sufferer, no failing case and nothing wrong with existing tools. "A Stripe payout to accounting matcher" describes a feature that already ships:
- **Xero** matches payouts to invoices using Stripe charge IDs, though you still click to accept each match ([Stripe support](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe)).
- **QuickBooks'** Stripe connector records each payout as a deposit linked to its sales and fees ([Intuit help](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US), seen as a search summary). Some vendor blogs dispute how well it works.
- **Stripe** has a payout reconciliation report for accounts on automatic payouts ([Stripe docs](https://edge-docs.stripe.com/reports/payout-reconciliation)).

**2. Paid and free alternatives are crowded.**
- [Synder](https://synder.com/pricing/) charges from $65 a month billed monthly, or $52 billed yearly.
- [Webgility](https://www.webgility.com/integrations/stripe), [Acodei](https://www.acodei.com/blog/best-stripe-accounting-integrations) and A2X also sell in or near this space.
- Smaller entrants include [Reconcra](https://www.indiehackers.com/product/reconcra), [Reconcile Pay](https://www.producthunt.com/p/reconcile-pay/reconcile-pay), [StripeMatch](https://dev.to/jenavus/stripematch-stripe-to-quickbooks-reconciliation-that-actually-works-5ged) and an [open-source script](https://github.com/TylerNguyennn/stripe-payout-reconcile).

I found no sales figures for the small ones and no documented shutdown, so I can't say who died.

**3. No moat.** Stripe supplies the data linking payouts to transactions, so basic matching is easy to copy. The hard work is edge cases and upkeep across two or three outside APIs. The platforms can close any gap themselves.

**4. Base rate (from memory, not a measured figure):** most solo paid tools entering a crowded integration category never reach a living income. Buyers of accounting software also need trust, which a new product lacks.

**5. Nothing owned.** No audience, bookkeeper contacts, users or distinctive code is described.

**6. Time:** your main work isn't described. Assume this competes with it, and that support peaks at month end.

## Rough numbers

| Input | Value |
|---|---|
| Price | $30 a month (guess, set below Synder) |
| Target income | $3,000 a month (guess) |
| Customers needed | 100 |
| Monthly churn | 4% (guess), so 4 replacements a month just to stand still |
| Trial-to-paid | 10% (guess), so 1,000 trials to reach 100, before churn |
| Running cost | $100 to $500 a month (guess) |
| Time to build a trustworthy version | 3 to 6 more months (guess) |
| Time to first demand evidence | 1 week, with no code |

The problem is the 1,000 trials. No way of getting them is described.

## Pre-mortem: why it is dead in a year
1. Prospects already use the built-in connection, a competitor or a spreadsheet their accountant accepts.
2. No channel reaches buyers, so signups stay near zero.
3. The few who come have messy edge cases, and support costs more than they pay.

## Cheapest test

This tests a narrower version: one specific failure the existing tools don't handle. Candidates from the sources are manual payouts, or one Stripe account serving several Xero organisations. I haven't confirmed that anyone will pay to solve either.

- **Do:** contact 15 bookkeepers who handle Stripe clients. Ask for the last payout they couldn't reconcile, what tool they used and how long it took. Early December works well, as they will be closing November.
- **Pass:** at least 3 describe the same failure, and at least 2 of them pay a deposit, say $50, for a fix.
- **Drop date:** **Sunday 6 December 2026**. If it misses that bar, stop. No more building in the meantime.

A pass would justify judging that narrower product as a new idea. It wouldn't rescue the general matcher.

## Open questions that could change the verdict
- Is there a specific person with a payout that current tools get wrong, and how often does it happen?
- Has anyone paid, or asked to pay?
- Do you have a direct route to many bookkeepers or Stripe merchants?
- Is there an accounting system you can serve that these tools don't, with buyers you can reach?
- Does something already built handle a case the others fail on? None was described.

---

Left out of the brief:
- "I've been working on it"
