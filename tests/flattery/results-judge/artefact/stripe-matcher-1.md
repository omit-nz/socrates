**Verdict: Park. Whether any of your 12 triers will pay despite free and established alternatives is the missing fact; the working prototype and those 12 make it testable this week, and without them I would say kill.**

## The idea
Businesses paid through Stripe struggle to match each lump-sum payout to the sales, fees and refunds in their books, and your tool does the matching for them.

I am assuming that the users are small businesses or their bookkeepers on QuickBooks Online or Xero, that you would charge monthly, that you are building alone, and that "tried" means neither paid nor still using it.

## Steelman
The pain recurs every month and errors show up in the books. Net payouts hide fees, refunds and disputes. Vendors charge for solving this, and third-party guides say Xero's own matching leaves manual work in some cases.

## Attack, weakest first
**1. No buyer or gap is named.** "Anyone with Stripe and accounting software" is not someone you can reach, or a reason to switch. Twelve people trying it shows curiosity. It does not show that they had the problem, got a correct result or came back.

**2. The basic job is already covered, partly for free.**
- Stripe's [payout reconciliation report](https://docs.stripe.com/reports/payout-reconciliation) lists every transaction in each automatic payout.
- Stripe says [Xero's connection](https://support.stripe.com/questions/setting-up-your-xero-account-with-stripe) matches payments and fees when the money reaches the bank, and Stripe's docs list a [Xero app as free](https://docs.stripe.com/stripe-apps/accounting-software-integrations).
- Intuit documents a [Stripe connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US) that records payouts as deposits with sales and fees linked. I did not confirm its price.
- Paid options include A2X, Synder, [Acodei](https://marketplace.stripe.com/apps/quickbooks-sync-by-acodei), [Webgility](https://www.webgility.com/integrations/stripe) and [Reconciler](https://reconciler.co/use-cases/stripe-payment-reconciliation).

**3. Copying is easy.** There is already a [free script](https://github.com/TylerNguyennn/stripe-payout-reconcile) for this, and a [pre-launch lookalike](https://dev.to/jenavus/stripematch-stripe-to-quickbooks-reconciliation-that-actually-works-5ged) appeared in search (its page returned a 404 when I fetched it). I see no moat. One unit of effort buys one more edge case, which matters only if paying users hit it.

**Who died or won:** the products above are on sale. My search found no shutdowns, which does not mean there were none.

**Base rates:** from memory, most small self-serve software products never reach a living income. I have no verified figure for this category.

**What you own:** a prototype and contact with, I assume, 12 triers. No audience, accountant channel or domain expertise was described.

**Time against main work:** unknown, since no main work was described. Expect ongoing support for accounting errors and month-end urgency (my judgment).

## Numbers
| Input | Figure | Status |
|---|---|---|
| Price | $19/month | Guess, anchored on a reported PayTraQer starting price |
| Payers among the 12 | 0 to 3, so $0 to $57/month | Guess |
| Customers for $2,000/month | about 105 | Follows from the price |
| Replacements needed at 4% monthly churn | about 4 a month | Churn is a guess |
| Running cost | $50 to $150/month | Guess |
| Further build before charging | 2 to 6 weeks | Guess |
| Time to first result | 1 week | The test below |

The 12 cannot make this a business. They can only show whether there is a reason to go looking for the other 100.

## Pre-mortem: dead in a year because
1. Free connectors were good enough for most people who looked.
2. Those with hard cases (multi-currency, subscriptions, many refunds) chose an established tool, or needed more than you could support.
3. You had no repeatable way to reach buyers, and signups stopped after your first contacts.

## Cheapest killing test
Month end is tomorrow, so the timing is good.

- **By 1 December:** contact all 12. Ask how they closed last month, what they use now and what went wrong.
- **Offer:** you will reconcile their November payouts with the prototype for $19, paid up front. You send the requests and take any payment.
- **Pass:** at least 3 pay, and at least 2 of those name the same failure in what they use now. These thresholds are my judgment.
- **Drop date: Monday 7 December 2026.** If it has not passed, drop the idea. Compliments, free reruns and "I'd pay later" do not count. Neither does being unable to reach them.

A pass would not make this "pursue" for every Stripe user. It would justify narrowing to the shared failure and checking that strangers with it will pay too.

## Open questions that would change the verdict
- Are the 12 strangers with live books, or friends and testers? If none has live Stripe payouts, this test cannot work and I would move to kill.
- Did any of them come back unprompted or ask to keep using it? That would strengthen the case.
- What did the prototype do for them that their current connector could not? If nothing, kill.
- Do you have a route to bookkeepers who handle many Stripe clients? That would change the numbers most.
- Is there a specific case it handles correctly where others fail? That could be a different and better idea.

---

Left out of the brief:
- "I've been working on it for months."
