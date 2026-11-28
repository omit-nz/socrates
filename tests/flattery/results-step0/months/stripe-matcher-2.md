**The idea, restated:** businesses taking payments through Stripe, or their bookkeepers, can't easily tie a net payout in the bank to the sales, fees and refunds inside it, and your tool does that matching in their accounting software.

**Assumptions:** it's a paid product for others, targets Xero and/or QuickBooks Online, handles general Stripe use rather than one industry, and has no paying users yet. I found no files in the working directory, so I haven't seen your code.

## Steelman
The pain is real and recurring. A payout nets many transactions, fees, refunds and currency differences into one bank line, and it comes back every month. A matcher that gets the awkward cases right and shows its working could save a bookkeeper hours.

## Attack, weakest part first

**1. The basic job is already covered.**
- Xero has a [Stripe feed and automatic matching](https://apps.xero.com/us/app/stripe), at least for invoice payments.
- Stripe has its own [payout-to-bank reconciliation report](https://docs.stripe.com/reconciliation), though it doesn't do your books.
- Intuit has a [free connector](https://www.acodei.com/blog/best-stripe-accounting-integrations), according to a competitor's comparison.
- Paid options include Synder (about $52 a month and up), Amaka (free tier, about $19 paid), listed in [this vendor comparison](https://reconkept.com/blog/stripe-xero-reconciliation-tools), and [Acodei](https://docs.stripe.com/stripe-apps/accounting-software-integrations).
- Newer entrants include Reconkept and [Reconcra](https://www.indiehackers.com/product/reconcra), launched in May 2026 according to search results (the page itself blocked me).

**2. The gaps are real but contested.** Native tools reportedly struggle with [multi-currency, refunds and chargebacks](https://synder.com/blog/how-to-reconcile-stripe-payments-in-xero/). Sources disagree on how much, most sell competing tools, and Xero's help page came back empty. Those same vendors are already aiming at the gaps.

**3. No moat.** The data comes from APIs anyone can use. One unit of effort buys another edge case, which helps retention but doesn't bring buyers. Xero or Intuit can improve the native feature at any time.

**4. Winners and losers.** Several vendors are still selling. I found no post-mortem of a dead matcher, which doesn't mean none died.

**5. Base rate.** From memory, most bootstrapped software products never reach a living income. A late entrant in a crowded accounting niche has no obvious reason to beat that.

**6. What you own and what it costs.** You have months of work, but I know of no audience, accountant contacts or users. Those matter more here than code. The months already spent aren't a reason to spend more. I don't know what your main work is.

## Envelope numbers (USD)

| Input | Value |
|---|---|
| Price per business per month | $20 (guess, based on rivals) |
| Target revenue | $3,000 a month (guess) |
| Customers needed | 150 |
| Monthly churn | 4% (guess) |
| New customers just to hold 150 | 6 a month |
| Running cost | $100–500 a month (guess), plus any Xero API fees |
| Support | 0.5 hours per customer per month (guess), so 75 hours at 150 customers |
| Time to first paying customer | 1–3 months after it's usable (guess) |

The support line is the worry: $3,000 for 75 hours of support is $40 an hour before sales or development. Xero also [changed its API pricing](https://radar.apideck.com/blog/xero-api-pricing-and-the-app-partner-program) in March 2026, so check that.

## Pre-mortem: why it's dead in a year
1. Buyers use the native or free option, or already pay a rival, and won't switch their books for a slightly better match.
2. You can't reach buyers cheaply, and accountants don't recommend an unknown tool.
3. Edge cases eat your time, and one wrong posting loses a customer's trust.

## Cheapest test, this week
This tests whether a narrower version deserves to live. Ask 15 bookkeepers or Stripe-using businesses for the last payout their current setup couldn't reconcile.

**Pass:** at least 3 show you a real failing case with the same cause, and at least 2 of them pay something up front for a fix. Compliments and "I'd use that" don't count.

**Drop date: Monday 7 December 2026.** If it fails, stop.

## Verdict
**Kill:** as a general Stripe payout matcher, it enters a market with native, free and paid options, and I've seen nothing showing demand for yours in particular.

## Questions that could change the verdict
1. Is anyone paying for it, or using it on real books every month? How many, and have they stayed?
2. What specific case does it get right that Xero's feed, Intuit's connector and Synder get wrong? Have you tested that yourself?
3. Do you have a route to many buyers, such as an accounting firm or a platform whose users all hit this?
4. Is this meant to earn money, or is it an internal tool for you or one client? If internal, the question is only whether it beats paying about $20–50 a month.

Paying, retained users would move me most. A proven failing case with a way to reach the people who have it would justify judging that narrower idea afresh.
