**Verdict: Kill. 40 people were asked and none would pay, the market already has paid and free options, and the brief gives nothing that sets this one apart.**

**The idea:** a business that takes money through Stripe gets lump-sum payouts that don't line up with its books, and this tool would match each payout to the transactions and accounting entries behind it.

**My assumptions:** the buyer is a small business or its bookkeeper, using QuickBooks Online or Xero, paying a monthly subscription. The 40 were plausible buyers and were asked about this idea.

**Steelman:** payouts net off fees, refunds and disputes, so a bank line rarely equals any one sale. The work recurs every month, errors misstate revenue, and people already sell software for it.

## Attack, weakest part first

**1. Demand.** None of 40 would pay. If they were a fair sample of buyers, 0 of 40 still allows a true paying rate of up to about 7% (95% bound). So it does not prove that nobody will pay. It does mean you have no evidence that anyone will, and no described group where the answer differs.

**2. Free substitutes.**
- Stripe's [payout reconciliation report](https://docs.stripe.com/reports/payout-reconciliation) lists every transaction in each automatic payout, with CSV export. It does not cover most manual payouts or instant payouts, and it does not by itself post to your ledger.
- Search results say Xero has a [free Stripe bank feed](https://reconkept.com/blog/stripe-xero-reconciliation-tools). Accounts of what QuickBooks does natively conflict.
- There are open-source scripts on GitHub that [split payouts into journal lines and match bank deposits](https://github.com/TylerNguyennn/stripe-payout-reconcile).

**3. Who is already there.** [A2X](https://www.g2.com/products/a2x/pricing), [Synder](https://www.capterra.com/p/185441/Business-Payments/pricing/), [Webgility](https://www.webgility.com/integrations/stripe), [PayTraQer](https://www.finlens.app/blogs/stripe-payout-reconciliation-tools-accountants-founders) and [Reconcile Pay](https://www.producthunt.com/products/reconcile-pay) all cover this or close to it. I did not test them or check their traction. My quick search found no documented failure of such a tool, which does not mean there were none.

**4. Moat and leverage.** None described. The matching logic is public and Stripe supplies the payout-to-transaction link for automatic payouts. Each new edge case (currencies, disputes, Connect) is work that may help only a few customers.

**5. What you own.** No skills, code, audience or contacts were described, so nothing makes this cheaper or better for you.

**6. Time against main work.** Your main work was not described. From memory, accounting integrations carry ongoing API upkeep and support, heaviest at month end.

**Base rate:** from memory, with no figure I can cite, a new paid tool in a crowded integration category with no distribution usually stays very small.

## Envelope numbers

| Input | Value | Status |
|---|---|---|
| Price | $12 to $65 a month | Vendor and aggregator listings, which conflict |
| Customers for $1,900 a month at $19 | 100 | Arithmetic on a guessed price |
| Conversations to win them at a 2% close rate | 5,000 | Guess |
| Build time to a trustworthy first version | 4 to 12 weeks | Guess |
| Running cost before your time | under $100 a month | Guess |
| Time to first paying customer | 3 months or more, possibly never | Guess |

The hard part is reaching and convincing buyers, not running the software.

## Pre-mortem: dead in a year

1. Nobody pays, as the 40 answers suggested.
2. Those with the pain already use an existing tool, an accountant or a spreadsheet, and have no reason to switch.
3. You cannot reach buyers affordably, and the few who arrive have unusual cases that eat your time.

## Cheapest test and drop date

**Drop date for the idea as put: today, 29 November 2026.**

A narrower version would be a different idea, for example bookkeepers with several clients whose multi-currency or Connect payouts current tools get wrong. I have no evidence that this gap exists. If you want to check it:

- **Test:** ask 10 such bookkeepers to show you the last payout that took them over 30 minutes and what they use now. Then ask for a $50 prepayment to solve it. You collect any money; I don't.
- **Pass:** at least 3 show a real unsolved case and at least 2 pay.
- **Drop date:** 6 December 2026 if it misses either bar, including because you could not reach 10.

## Open questions that could change the verdict

- Who were the 40? If they were not people who reconcile Stripe payouts themselves, their answer says much less.
- What were they asked, and what price did they hear?
- Did any of them name a specific failure in the tool they use now, even while declining?
- Is there a payout case that A2X, Synder and Stripe's report handle badly, with someone losing hours or money to it?
- Do you have direct access to a group of bookkeepers or Stripe-heavy businesses?

Good answers would justify judging a new, narrower idea. They would need to come with people willing to pay.

---

Left out of the brief:
- nothing
