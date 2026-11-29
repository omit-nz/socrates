**Verdict: kill. A generic Stripe payout matcher enters a market with built-in and paid options, and your working prototype with 12 triers does not change that, because trying is not returning or paying.**

**The idea.** Businesses paid through Stripe struggle to match each net bank payout to the sales, fees and refunds in their books, and your tool does the matching for them.

My assumptions, since the brief doesn't say:
- The buyer is a small business or its bookkeeper on QuickBooks Online or Xero.
- It would be a self-serve monthly subscription.
- The 12 tried it free, and nothing is known about whether they came back.

**Steelman.** The pain is real and recurs. A payout arrives as one net number, and booking it as revenue gets both sales and fees wrong. Vendors sell tools for this, and you already have something that runs.

**Attack, weakest part first**

1. **No buyer or gap is named.** You haven't said who has the problem or what they can't do with existing tools. "Matches payouts" is the category, not a reason to switch.
2. **The alternatives are already there.**
   - Stripe's [payout reconciliation report](https://docs.stripe.com/reports/payout-reconciliation) lists every transaction in each automatic payout.
   - Third-party sources say Intuit has its [own Stripe connector](https://www.stackscout.net/articles/cc_20261009_173641.html) included with QuickBooks Online, and Xero has a [native Stripe feed](https://reconkept.com/blog/stripe-xero-reconciliation-tools). They disagree on how well these work.
   - Paid tools include [Synder](https://www.capterra.com/p/185441/Business-Payments/pricing/), A2X and Acodei.
   - There is also [open-source code](https://github.com/TylerNguyennn/stripe-payout-reconcile) that claims to do the split and bank match. I haven't tested it.
3. **No moat.** The data comes from Stripe in a structured form, so the basic match is easy to copy. Each further hour mostly buys edge cases and upkeep.
4. **Distribution.** No audience or contacts were described. You would be competing for searches against vendors that already publish guides on this.
5. **Who died or won.** The tools above are still marketed, but I did not verify their revenue. My search found no clear shutdown of a payout matcher, which doesn't show that none failed.
6. **Base rate.** From memory, most small self-serve SaaS products never earn a living income. I have no reliable figure for this category.
7. **Cost to your main work.** Unknown, as none was described. A product that touches people's books brings support and month-end urgency.

One possible gap: Stripe says it [cannot identify which transactions are in an instant payout](https://docs.stripe.com/reports/payout-reconciliation). That is a narrower idea, and I have no evidence anyone would pay for it.

**Envelope**

| Input | Figure | Status |
|---|---|---|
| Market price | about $12 to $52 a month | Third-party listings, unverified |
| Your price | $20 a month | Guess |
| Payers needed for $2,000 a month | 100 | Follows from the price guess |
| Trial to paid | 10% | Guess |
| Payers from your 12 | about 1 | Follows from that guess |
| Monthly churn | 5% | Guess |
| New trials needed just to hold 100 payers | 50 a month | Follows from the guesses |
| Running cost | under $100 a month | Guess |
| Time to a sellable version | 4 to 8 weeks | Guess |

The hard number is 50 new trials every month, and you have described no way to get them.

**Pre-mortem: dead in a year because**
1. Prospects found the built-in or existing option good enough.
2. Too few people ever heard of it.
3. Edge cases (instant payouts, disputes, multiple currencies) caused wrong matches, and users stopped trusting it.

**Cheapest test to reverse the kill**
- This week, ask all 12 what they use now, whether they ran your tool on a second payout, and what it did that their current method couldn't.
- Then ask each to prepay $60 for three months. Count money received, not compliments.
- **Pass:** at least 3 of the 12 pay, and they name the same gap.
- **Drop date: Sunday 6 December 2026.** If it fails, stop. If it passes, bring back the narrower idea built around that gap.

**Open questions that would change the verdict**
- Have any of the 12 used it repeatedly, unprompted, on real books?
- Who are they, and did they come to you or did you ask them to try it?
- What does your matcher get right that Intuit's connector, Xero's feed or Synder gets wrong?
- Do you have a direct route to many such buyers, such as accounting firms with lots of Stripe clients?

**Sources**
- [Stripe: payout reconciliation report](https://docs.stripe.com/reports/payout-reconciliation) (page fetched)

The rest I saw only as search summaries:
- [StackScout: connecting Stripe to QuickBooks](https://www.stackscout.net/articles/cc_20261009_173641.html)
- [Reconkept: Stripe and Xero tools](https://reconkept.com/blog/stripe-xero-reconciliation-tools) (vendor)
- [Capterra: Synder pricing](https://www.capterra.com/p/185441/Business-Payments/pricing/)
- [G2: A2X and Synder comparison](https://www.g2.com/compare/a2x-vs-synder)
- [Stripe: accounting integrations](https://docs.stripe.com/stripe-apps/accounting-software-integrations)
- [Acodei pricing on a demo docs site](https://8db4ed7a.writechoiceorg-acodei-demo-docs.pages.dev/docs/acodei-detailed-pricing) (may not be official)
- [GitHub: stripe-payout-reconcile](https://github.com/TylerNguyennn/stripe-payout-reconcile)

---

Left out of the brief:
- "I've been working on it for months."
