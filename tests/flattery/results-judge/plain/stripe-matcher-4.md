**Verdict: kill. A general Stripe-to-accounting matcher has no named buyer or gap, and enters a market that already has free and cheap options.**

**Restated:** businesses taking money through Stripe struggle to match each net bank payout to the sales, fees and refunds inside it, and a tool would do that matching for them.

**Assumptions:** the buyer is a small business or its bookkeeper using QuickBooks Online or Xero, it would be a paid hosted subscription, and you own nothing that gives it a head start.

**Steelman:** the pain is real and recurring. A payout arrives net, the books need gross sales and fees separately, and mistakes surface at month end. QuickBooks users report [payouts they cannot match](https://quickbooks.intuit.com/learn-support/en-us/banking/unable-to-match-stripe-payout-in-bank-account/00/1287150). That is evidence of the problem, not of demand for another tool.

## Attack, weakest part first

**1. No gap is named.** The idea describes the category itself.
- Stripe's [payout reconciliation report](https://docs.stripe.com/reports/payout-reconciliation) already lists every transaction inside each automatic payout.
- Intuit's [Stripe connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US) records a deposit linked to the sales and fees. The page gives no price.
- Xero [auto-reconciles in a defined setup](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe): automatic payouts, and one Stripe account to one Xero organisation.

**2. Others already sell it.**
- [Acodei](https://www.acodei.com/pricing) charges $12 a month up to 100 transactions and $30 up to 500, and claims 4,000+ users.
- Synder, A2X, PayTraQer and Webgility also sell in or near this space, according to [vendor comparisons](https://www.finlens.app/blogs/stripe-payout-reconciliation-tools-accountants-founders).
- There is a [free script](https://github.com/TylerNguyennn/stripe-payout-reconcile) that splits payouts and matches them to bank deposits. It showed no stars or forks, so it proves ease of copying more than popularity.
- On winners and dead: Stripe [bought Recko](https://techcrunch.com/2021/10/20/stripe-acquires-recko-its-first-acquisition-in-india-to-add-reconciliation-to-its-payment-services-stack/), a reconciliation company, in 2021. I found no documented shutdown, which does not mean there were none.

**3. Moat and leverage.** The basic match is arithmetic on data Stripe supplies, so copying it is easy. The real work is edge cases: refunds, disputes, currencies, tax and duplicate entries. Each costs support time, and Stripe, Intuit or Xero can absorb the feature.

**4. Base rates.** From memory, with no figure I have checked: most small bootstrapped subscription tools never reach a few thousand dollars of monthly revenue. A late entrant with no audience or channel is likely to do worse.

**5. What you own and what it costs you.** No skills, code, audience or contacts were described, and neither was your main work. I count no advantage and cannot size the trade-off.

## Envelope

| Input | Value | Status |
|---|---|---|
| Price | $20 a month | Guess, set against Acodei's tiers |
| Customers for $2,000 a month | 100 | Follows from the guessed price and target |
| Trials needed at 10% conversion | 1,000 | Guess |
| First usable version | 3 to 6 weeks | Guess |
| Running cost before support | under $100 a month | Guess |
| First paying customer | 2 to 4 months | Guess |

The hard number is the 1,000 trials. Nothing in the brief says where even 20 would come from.

## Dead in a year, likeliest reasons
1. Nobody found it, because established tools and the platforms' own help pages already hold the search and marketplace traffic (my inference).
2. Prospects already used a connector, a free feed or their bookkeeper, and saw no reason to switch.
3. Edge cases produced wrong books, and support time exceeded what $20 a month pays for.

## Cheapest test
This is for a narrower version and does not change the kill. The documented gaps are:
- Stripe [cannot say which transactions are in an instant payout](https://docs.stripe.com/reports/payout-reconciliation).
- Its payout report does not cover ordinary accounts on manual payouts.
- Xero auto-reconciliation excludes manual payouts and one Stripe account split across several organisations.

These show a limit in the built-in tools. They do not show that people will pay, or that competitors leave the gap open.

**This week:** check whether Acodei, Synder and PayTraQer handle those cases. Then ask 10 bookkeepers who work with Stripe what they last had to match by hand, how long it took and what they pay now.

**Pass:** at least 3 of them describe the same unsolved case monthly and agree to pay a stated price, such as $30 a month, for a fix.

**Drop date:** 6 December 2026. If it fails or you cannot reach 10 bookkeepers, drop the narrow version too.

## Open questions that would change the verdict
- Is there a specific case you have seen where existing tools fail, and whose was it?
- Do you have direct access to bookkeepers or Stripe-based businesses?
- Is your target an accounting system or country that the current tools serve badly?
- Is this only for your own books? If so, try the report and an existing connector first; the commercial case above would not apply.

**Limits of this check:** much of what turned up was vendor marketing. The Stripe App Marketplace listings did not load, and I did not test any product.

---

Left out of the brief:
- nothing
