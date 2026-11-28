**Verdict up front: kill the general version.** It's a real chore, but you loving it isn't evidence that anyone will pay you to fix it.

**The idea:** small businesses paid through Stripe get one net bank deposit covering many charges, fees and refunds, and your tool would split it and match it in their accounts automatically.

**My assumptions:** Xero (your .nz address suggests it), direct Stripe users rather than platforms, a small subscription, and you building it alone alongside other work.

**Steelman:** the pain recurs every month and errors distort revenue and fees. The output can be checked to the cent, Stripe and Xero both have APIs, and businesses that depend on it are unlikely to switch casually.

## Attack

**1. It already exists, including for free (weakest part).**
- Stripe lists a [Xero app, free to all users](https://docs.stripe.com/stripe-apps/accounting-software-integrations), that syncs sales, fees, refunds and payouts into a Xero bank feed.
- Paid options include [Synder](https://apps.xero.com/us/app/synder) (rated 4.7 from 147 reviews), Amaka, A2X and [Reconkept](https://reconkept.com/blog/stripe-xero-reconciliation-tools), which pitches almost exactly your idea.
- Sources disagree on how much the free route does. Reconkept, a competitor, says it only brings in net payouts. Test this before believing any gap exists.

**2. The leftover work is the hard part.** One [accountants' guide](https://www.smallaccountants.co.uk/blog/posts/stripe-payouts-xero-reconciliation.html) lists what stays manual: review, deposit matching, month-end clearing balance checks, disputes and foreign exchange. Much of that is judgement, and a matcher alone doesn't remove it.

**3. Who won or died.** Synder and A2X are still operating. I found no named shutdown, which doesn't mean nobody failed. From memory, most solo accounting add-ons stay very small; I have no reliable base rate.

**4. No moat, and a platform toll.** Matching payout lines is straightforward to copy, and Stripe or Xero can improve their own feed. Listing in the Xero App Store needs at least the [Plus tier at A$245 a month](https://developer.xero.com/pricing). One unit of effort buys one more small subscription unless accountants resell it.

**5. What you own.** The working directory is empty, and you've told me of no code, audience or accountant contacts. I assume no head start.

**6. Time.** Accounting errors land on you, with support peaking at month end. That competes directly with your main work.

## Numbers

| Input | Value |
|---|---|
| Price | A$30/month (guess) |
| Build a trustworthy first version | 6–10 weeks part time (guess) |
| Xero fee, unlisted, up to 50 connections | A$35/month; up to 5 is free |
| Xero fee, listed | A$245/month, so about 9 customers to cover it |
| Revenue at 50 customers | A$1,500/month |
| Customers for A$10,000/month | about 335 |
| Support | 30 minutes per customer per month (guess), so 25 hours at 50 customers |
| First paying customer | 2–4 months (guess) |
| Number of reachable buyers | unknown |

## Dead in a year, most likely because
1. The free feed plus bank rules was good enough for small users, and bigger ones already had Synder or similar.
2. You couldn't reach buyers affordably without an App Store track record or accountant referrals.
3. Edge cases (currencies, disputes, tax) ate your time, and one wrong figure lost an accountant's trust.

## Cheapest test (you run it)
By **Sunday 6 December**, talk to 10 bookkeepers or businesses using Stripe with Xero. Ask each to show you last month's reconciliation: what they use, how long it took and what broke.

**Pass:** at least 3 have tried an existing option, still lose an hour or more a month to the same specific problem, **and** pay NZ$50 up front for you to solve it by hand.

**Drop date:** if that fails, drop it on **6 December 2026**. Compliments and "I'd use that" don't count.

## Verdict
**Kill** the general Stripe payout matcher: free and established tools cover it, and I see no edge for you. A narrow failure that those tools handle badly would be a new idea worth judging.

## Questions that would change this
- Have you hit this yourself, and where exactly did the existing tools fail?
- Do you have access to accountants or bookkeepers with many Stripe clients?
- Is there one niche, such as multi-currency or a particular industry's software, where the matching needs data the others don't read?
- Is this for income, or an internal tool for your own books? For your own books, try the free feed first.
- Are you on something other than Xero?

**Other sources:** [Xero's Stripe app listing](https://apps.xero.com/us/app/stripe) (its low rating is mostly a few visible complaints about fees and payout speed, so I don't count it as evidence of a matching gap) and [Stripe's payout reconciliation report](https://docs.stripe.com/reports/payout-reconciliation), which already breaks down automatic payouts.
