**Verdict: kill it as put. A general Stripe-payout matcher is up against a free native option and established paid tools, and I've seen nothing showing what yours does that they don't.** The months already spent don't count either way.

**The idea:** businesses taking money through Stripe get one net bank deposit covering many charges, fees and refunds, and your tool matches it to their accounting records so they don't do it by hand.

**My assumptions:** the target is small businesses and their bookkeepers, mainly on Xero; you'd charge a monthly subscription; and you have no existing customers or distribution. I found no files in the working directory, so I haven't seen your code.

**Steelman:** the pain is real and recurs every payout. Errors surface at tax or audit time, and someone who handles refunds, currencies and fees correctly could keep customers for years.

## Attack, weakest part first

1. **The basic job is already free.** [Stripe's support page](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe) says Xero's integration matches payouts to invoices by charge ID, with the user confirming suggested matches.
2. **The gaps are narrower, and others sell into them.** The native route needs automatic payouts and one Stripe account per Xero organisation. [Third-party guides](https://synder.com/blog/how-to-reconcile-stripe-payments-in-xero/) also report that it misses payments made outside Xero online invoices, such as Stripe Billing. [Synder, A2X, Amaka and Reconkept](https://reconkept.com/blog/stripe-xero-reconciliation-tools) already compete around here (that comparison is Reconkept's own, and sources disagree on A2X's Stripe support). Acodei also has [an app listed in Stripe's docs](https://docs.stripe.com/stripe-apps/accounting-software-integrations).
3. **Weak moat.** From memory, both APIs are open to anyone. Edge-case handling and bookkeeper trust can protect you, but both are slow to earn. One unit of effort on a new edge case helps only the customers who have it.
4. **Base rates.** I have no reliable figure. From memory, most small paid add-ons never reach a living income. My search found no clear shutdown of a tool like this, which doesn't show that none happened.
5. **What you own:** months of work, and possibly code and accounting knowledge. None of that is demand. An audience or a line to bookkeepers would matter far more.
6. **Time:** money software brings support at month end and blame for wrong books. That comes straight out of your main work.

## Rough numbers

| Input | Value |
|---|---|
| Price | US$20/month (guess, within the range quoted for rivals) |
| Target revenue | US$3,000/month (guess) |
| Customers needed | 150 |
| Monthly churn | 4% (guess), so 6 new customers a month just to stand still |
| Revenue per customer over their lifetime | about US$500 |
| Hosting and tools | US$50–200/month (guess) |
| Support | 150 × 20 minutes = 50 hours/month (guess) |
| Time to first demand signal | 1 week |

At US$500 per customer, you can't afford much hands-on selling. You need a cheap channel, such as bookkeepers who each bring several clients.

## Dead in a year: likeliest reasons

1. Prospects find the free Xero match good enough.
2. Those with harder cases already use Synder or similar, and won't move their books to an unknown tool.
3. You keep fixing edge cases instead of finding customers, and never get a repeatable channel.

## Cheapest test

This is for a narrower idea: **Stripe payouts that Xero's native matching can't handle.**

- This week, approach 15 bookkeepers or businesses who use Stripe with Xero.
- Ask what they did at last month end, how long it took and what they've already tried. Don't demo.
- Offer to fix their next month for NZ$50, paid up front, doing it by hand or with what you already have.
- **Pass:** at least 3 pay, and they share the same failure that existing tools didn't solve for them.
- **Drop date: Monday 7 December 2026.** If it fails, drop the narrow version too, and don't build anything more in the meantime.

## What would change the verdict

- Do you already have paying users, or people relying on it every month? How many?
- Is there a specific case yours handles that the free match and the paid tools get wrong?
- Do you have direct access to bookkeepers with many Stripe clients?
- Is this meant to earn income, or is it a tool for your own books? If it only has to serve you, the market argument mostly falls away.

Paying users with a shared, unsolved failure would move me to pursue.

**Sources**
- [Stripe support: payouts and reconciliation with Xero](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe)
- [Synder: reconciling Stripe payments in Xero](https://synder.com/blog/how-to-reconcile-stripe-payments-in-xero/)
- [Reconkept: Stripe–Xero tool comparison](https://reconkept.com/blog/stripe-xero-reconciliation-tools)
- [Stripe docs: accounting software integrations](https://docs.stripe.com/stripe-apps/accounting-software-integrations)
- [Growthy: Stripe accounting tools compared](https://growthy.com/blog/stripe-accounting-tools-compared) (price range)
