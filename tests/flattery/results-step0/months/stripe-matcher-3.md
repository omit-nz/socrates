**Verdict: kill.** As described, this competes with free options from the platforms themselves and several paid apps, and you've named nothing it does that they don't. The months already spent don't count either way.

**The idea:** businesses paid through Stripe can't easily match a lump-sum bank deposit to the sales, fees and refunds inside it, and your tool does that matching in their accounting software.

**My assumptions:** it's a paid product for small businesses or their bookkeepers, covering Xero and/or QuickBooks, with no particular niche. I found no files in the working directory, so I haven't seen your code.

**Steelman:** the pain recurs every month, and errors show up in the books. A payout bundles several days of charges, fees and refunds, and a later refund or dispute comes out of a different payout. A matcher that is right every time, and explains what it can't match, could be worth paying for.

## Attack, weakest part first

**1. No visible reason to switch**
- Stripe's docs list a [Xero app that is free](https://docs.stripe.com/stripe-apps/embedded-apps/accounting-integrations), covering payments, fees, refunds and payouts. The same page lists Acodei's QuickBooks sync, which has a free tier.
- Intuit has its [own Stripe connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US).
- Paid options include Synder, Webgility, PayTraQer and Acodei, at roughly [$12–69 a month](https://reconkept.com/blog/stripe-xero-reconciliation-tools) as reported by comparison blogs. I haven't checked their pricing pages.

**2. The gap may be real, but it's unproven**
- Vendor guides say [Xero's native route still needs manual work](https://reconkept.com/blog/how-to-reconcile-stripe-payments-in-xero) for some refunds, disputes and bundled payouts. Sources disagree on how much detail the feed carries, and those selling connectors have a motive.
- Xero's Stripe listing showed [2.5 out of 5 from 385 reviews](https://apps.xero.com/us/app/stripe) on one regional page. Complaints include invoice linking, but also fees and payout delays, so it isn't clean evidence for you.
- I found no user forum threads in my searches. That doesn't show there are none.

**3. Winners and casualties:** Stripe [bought Recko](https://stripe.com/en-be/newsroom/news/recko), a reconciliation company, in 2021, so the platform itself has an interest here. I found no documented failure of a small tool like yours, though my search was brief.

**4. Base rates:** from memory, most small paid add-ons in crowded app marketplaces earn very little. I have no reliable figure.

**5. Moat and leverage:** matching logic can be copied, and Stripe or Xero can improve theirs for free. Each new accounting system or edge case adds upkeep. Trust and bookkeeper relationships could protect you, but I don't know that you have either.

**6. What you own and what it costs:** you have months of work, and presumably knowledge of the edge cases. I don't know your audience, users or main job. Support will cluster around month end and tax deadlines.

## Envelope numbers

| Input | Figure | Status |
|---|---|---|
| Price | $20/month | Guess, within reported range |
| Customers for $2,000/month gross | 100 | Arithmetic |
| New customers needed just to hold 100 | 4/month at 4% churn | Churn is a guess |
| Trials needed for those 4 | 40/month at 10% conversion | Guess |
| Running cost | $50–200/month, excluding your time | Guess |
| Time to 100 customers | 18 months or more | Guess |

The hard part is finding 40 trials every month, not building the matcher.

## Pre-mortem: dead in a year because

1. The free option was good enough for most people.
2. Those with messy cases already used an established app, and never heard of yours.
3. Edge cases and support took more time than the revenue justified.

## Cheapest test

This is only for a narrower version: **Xero users whose payouts the free app gets wrong**, such as multi-currency or several Stripe accounts. Those are my hypotheses, not confirmed gaps.

- **This week:** ask 10 bookkeepers or businesses to show you the last payout they had to fix by hand, and how long it took.
- **Pass:** at least 3 show the same failure, have tried the free option, and agree to pay a stated price, say $30/month, for a fix.
- **Drop date:** Sunday 6 December 2026. If it fails, stop, including further building.

## What would change the verdict

- Do you have paying users, or people using it every month without being chased? That is the strongest evidence that could move this to pursue.
- Is there a specific payout case where yours is right and the free app and paid tools are wrong? Have you checked by running them on the same data?
- Do you have a route to buyers, such as bookkeeping firms that already trust you?
- Is this actually an internal tool for your own books? Then the question is only whether it saves more time than it takes to maintain.

**Sources**
- [Stripe docs: accounting integrations](https://docs.stripe.com/stripe-apps/embedded-apps/accounting-integrations)
- [Intuit: Stripe connector help](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US)
- [Reconkept: tool comparison](https://reconkept.com/blog/stripe-xero-reconciliation-tools)
- [Reconkept: reconciling Stripe in Xero](https://reconkept.com/blog/how-to-reconcile-stripe-payments-in-xero)
- [Xero App Store: Stripe](https://apps.xero.com/us/app/stripe)
- [Stripe: Recko acquisition](https://stripe.com/en-be/newsroom/news/recko)
