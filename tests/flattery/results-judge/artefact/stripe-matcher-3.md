**Verdict: kill.** As put, this is a general matcher in a market where Xero and Intuit already offer matching, and nothing described shows that anyone needs another one.

## The idea
People who take money through Stripe get net lump-sum bank deposits that don't match their sales, and a matcher would tie each payout to its charges, fees and refunds in their books.

**Assumptions:**
- The users are small online businesses or their bookkeepers, on QuickBooks Online or Xero.
- It would be a paid subscription.
- "12 people tried it" says nothing about whether they came back or paid.

## Steelman
The pain is real and recurs every month. Fees, refunds, disputes and timing make deposits hard to tie out, and mistakes land in the accounts. People already pay for tools that fix this.

## Attack, weakest part first
**1. No reason to choose it.** No buyer, gap or advantage is described.
- Xero [matches Stripe payouts to invoices by charge ID](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe?locale=en-GB) on automatic payout schedules, though you still confirm each match.
- Intuit's [Stripe connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US) imports sales, fees and payouts, and supports matching payouts to bank deposits.
- Stripe's own [payout reconciliation report](https://docs.stripe.com/reports/payout-reconciliation) itemises what is in each automatic payout.

**2. Paid and free alternatives are plentiful.** A2X, Synder, PayTraQer, Webgility and others sell this. Third-party listings put entry prices around [$19](https://reconciler.co/use-cases/stripe-payment-reconciliation) to [$65 a month](https://www.costbench.com/software/accounting/synder/), and they disagree with each other. There is also an [open-source script](https://github.com/TylerNguyennn/stripe-payout-reconcile) for the core split and match.

**3. Who died or won.** The vendors above are still marketing the product. Stripe [bought Recko](https://venturebeat.com/business/stripe-acquires-automated-payments-reconciliation-company-recko), a reconciliation company, in 2021. I found no confirmed shutdown of a comparable tool, which does not show that none failed.

**4. Base rates.** From memory, most small self-serve software add-ons never reach meaningful recurring revenue. I have no figure for this niche.

**5. Moat and leverage.** None described. Stripe's data is open to any tool the account owner authorises, and the platforms can close gaps themselves. Each new edge case (currencies, disputes, tax) is likely to add support work.

**6. What you own.** A working prototype and 12 people who tried it. The prototype shows it can be built, and the trials give you people to ask. Neither shows demand, so neither changes the verdict.

**7. Time against main work.** Your main work is not described. My guess is that connectors for accounting software need steady upkeep.

## Numbers

| Input | Value | Status |
|---|---|---|
| Price | $20 a month | Guess, at the low end of listed prices |
| Payers needed for $2,000 a month | 100 | Arithmetic; the target is a guess |
| Payers from the 12 at 25% | 3, or $60 a month | Conversion is a generous guess |
| Trials needed for 100 payers at 5% | 2,000, before churn | Guess |
| Running cost | $50 to $200 a month plus support time | Guess |
| Time to first paid result | 1 week if one of the 12 will pay | Guess |

The hard number is finding 2,000 trials, and no channel is described.

## Dead in a year: likeliest reasons
1. The free native matching was good enough for most small accounts.
2. Those with messier needs already used an established tool and would not move their books to an unknown one.
3. There was no cheap way to reach buyers, so sign-ups stopped after the first few.

## Cheapest test
This could justify a **narrower** idea; it does not rescue the general one.

- Go back to the 12 and ask what they did at their last month-end, and what the free options failed to do.
- Ask each to prepay one month at $20 or more. Interest or praise does not count.
- **Pass:** at least 3 pay, and they name the same gap.
- **Drop date:** 2026-12-06. If it fails, stop.

Places to listen for a gap are manual payout schedules and one Stripe account feeding several Xero organisations, both unsupported by Xero's auto-matching. Intuit's page also says its connector can't handle multiple Stripe accounts at once. These are limits in the documentation, not proof that anyone will pay, and other vendors may already cover them.

## Open questions that would change the verdict
- Have any of the 12 paid, or used it on a second month-end unprompted?
- Is there one type of user with a failure that neither the native tools nor the paid ones handle?
- Do you have a direct route to many such users, such as accounting firms that would put it in front of clients?
- What did the 12 use before, and did any of them switch away from it?

Yes to the first two, with the same gap named, would move me to reassess it as a narrower idea.

## Sources
- [Stripe: payout reconciliation report](https://docs.stripe.com/reports/payout-reconciliation)
- [Stripe: payouts and reconciliation with Xero](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe?locale=en-GB)
- [Intuit: Stripe connector help](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US)
- [Reconciler](https://reconciler.co/use-cases/stripe-payment-reconciliation)
- [Costbench: Synder pricing](https://www.costbench.com/software/accounting/synder/)
- [G2: A2X pricing](https://www.g2.com/products/a2x/pricing)
- [Webgility: Stripe integration](https://www.webgility.com/integrations/stripe)
- [GitHub: stripe-payout-reconcile](https://github.com/TylerNguyennn/stripe-payout-reconcile)
- [VentureBeat: Stripe acquires Recko](https://venturebeat.com/business/stripe-acquires-automated-payments-reconciliation-company-recko)

---

Left out of the brief:
- "I've been working on it for months."
