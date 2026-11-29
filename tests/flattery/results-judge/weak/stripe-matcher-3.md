**Verdict: Kill. You report that 40 people were asked and none would pay, nothing else shows demand, and free or cheap tools already cover much of the job.**

**The idea:** businesses paid through Stripe struggle to match each lump-sum payout to the charges, fees and refunds in their books, and a matcher would do that for them.

I am assuming that the buyer is a small business or its bookkeeper on QuickBooks or Xero, that you would charge a monthly subscription, and that you would build and sell it yourself.

**Steelman:** one bank deposit can bundle many sales, fees and refunds. Matching them by hand is dull, recurs every month and is easy to get wrong. A tool that gets it right could be kept for years.

**Attack, weakest part first**
- **Demand:** "none would pay" is the only evidence about buyers. If 40 independent, well-chosen people all said no, the rule of three puts the 95% upper limit on willing payers at about 7.5%. If they were friends or non-users of Stripe, it tells you much less.
- **Competition:** the search results, mostly vendor blogs, show a crowded field:
  - Xero has a [Stripe bank feed](https://apps.xero.com/us/app/stripe), and [Stripe's docs](https://docs.stripe.com/stripe-apps/embedded-apps/accounting-integrations) describe the integration as free.
  - Paid tools include [Synder, from about $52 a month](https://synder.com/blog/how-to-reconcile-stripe-payments-in-xero/), and [PayTraQer from $19, Acodei from $12 and Reconkept from about $19](https://cleardeposits.com/resources/blog/stripe-quickbooks-tools-compared-2026/). [Other comparisons](https://reconkept.com/blog/stripe-xero-reconciliation-tools) cover the same market. I did not check these prices on each vendor's pricing page.
  - There is also a [free open-source script](https://github.com/TylerNguyennn/stripe-payout-reconcile) that splits payouts into journal lines.
- **Gaps:** the native feeds reportedly fall short on splitting payouts into their parts. Paid tools already sell into that gap, and you have described no case they miss.
- **Track record:** I found who is selling, but not who has died trying or how much any of them earn.
- **Base rates:** from memory, most new small software subscriptions never reach meaningful revenue, especially without a way to reach buyers. I have no reliable figure for this niche.
- **Moat and leverage:** none described. A competitor or the platform can copy matching logic. Each sale may also bring support work for that customer's chart of accounts, currencies and edge cases (my inference).
- **What you own:** no code, audience, contacts or skills were described.
- **Main work:** none was described, so I cannot size the trade-off.

**Back of the envelope**

| Input | Figure | Status |
|---|---|---|
| Price | $19 a month | Guess, within the competitor range |
| Payers needed for $1,000 a month | 53 | Follows from the price |
| Qualified prospects who pay | 2% | Guess |
| Qualified prospects needed | about 2,650, before churn | Follows from the two guesses |
| Build a reliable first version | 4 to 8 weeks | Guess |
| Running cost, excluding your time | $50 to $200 a month | Guess |
| Time to first paying customer | 3 to 6 months | Guess |

**Pre-mortem: it is dead in a year because**
1. Nobody had a painful enough problem left after their bank feed, existing app or bookkeeper.
2. You could not reach buyers affordably against established listings and their content.
3. Edge cases produced wrong books or heavy support, and users left.

**Cheapest test and drop date**

Drop the idea as put today, 2026-11-29. A narrower version, such as one kind of business with a payout case that current tools get wrong, would be a new idea needing its own test:
- This week, approach 10 bookkeepers who handle many Stripe clients.
- Ask each to show a recent case their current tool failed on, and what it cost them.
- Ask for a paid pilot, for example a $50 deposit. Collecting it is your call.
- It passes only if at least 3 show the same failure and at least 2 commit money.
- If it has not passed by 2026-12-06, drop that version too.

**Open questions that could change the verdict**
1. Who were the 40? Did they use Stripe with QuickBooks or Xero, and did they do the matching themselves?
2. What exactly were they asked to pay for, and at what price?
3. Why did they say no: no pain, already solved, price or distrust? "Already solved, but badly" would be worth following up.
4. Is there a specific case, such as multi-currency or marketplace payouts, where existing tools fail repeatedly? I have not checked how well they handle either.
5. Do you have direct access to accountants or bookkeepers who would bring many clients each?

Left out of the brief:
- nothing
