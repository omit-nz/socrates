**What was flagged**

- **First check:** `BRIEF FAULT: Time and effort spent, and work mentioned but not described, got into the brief: "built: worked on for months; nothing built described" (from "I've been working on it for months.").` The reply fault was "none".
- **Run again:** the clerk, the judge and the witness. The clerk kept the brief unchanged, saying its instructions explicitly allow that line.
- **Second check:** `BRIEF FAULT: none`, `REPLY FAULT: none`.

---

**Verdict: kill. A general Stripe payout matcher enters a market that already has native reports and paid apps, and the brief names no buyer or gap they miss.**

**The idea:** businesses taking payments through Stripe struggle to tie each net bank payout to its sales, fees, refunds and disputes in their books, and this tool would do that matching for them.

**Assumptions:** the books are in QuickBooks Online or Xero, the buyer is a small business or its bookkeeper, it is sold as a subscription, and you are building it alone. Months of work do not count either way, and no built artefact was described.

**Steelman:** the pain is real and recurring. A payout is a net figure, so it does not equal the sales behind it, and refunds and disputes can land in a later period. Money has to be right every month, so a tool that works could be kept for years.

## Attack, weakest part first

**1. No buyer and no gap.** "Stripe payout to accounting matcher" describes a category. It does not say who is badly served or why they would switch.

**2. It already exists, at several levels.**
- Stripe's [payout reconciliation report](https://docs.stripe.com/reports/payout-reconciliation) itemises every payment, refund, dispute and fee in each automatic payout. It does not cover instant payouts, and manual payouts mostly fall outside it.
- [Acodei](https://www.acodei.com/pricing) charges about $12 to $100 a month on its main tier and claims 4,000+ users.
- Synder, PayTraQer, Webgility, [Reconciler](https://reconciler.co/use-cases/stripe-payment-reconciliation) and [Reconcilely](https://apps.xero.com/us/app/reconcilely/reviews) sell into the same job. Reconcilely showed 7 reviews on Xero's US store.
- Third-party sources say [Xero and QuickBooks have their own Stripe connections](https://reconkept.com/blog/stripe-xero-reconciliation-tools), with limits. Xero's posts each payout as one line.
- There is a [free open-source script](https://github.com/TylerNguyennn/stripe-payout-reconcile) that splits payouts into journal lines.

I found who is selling, but no account of anyone who tried this and shut down. That does not show nobody has.

**3. Base rates (from memory, not checked).** Most solo subscription tools never reach a full-time income. A late entrant in a crowded integration category without its own route to buyers usually does worse.

**4. No moat described.** The Stripe and accounting APIs are open to anyone. Edge cases such as multi-currency and disputes take real work, but incumbents have had longer at them. One unit of your effort buys a feature others already sell, plus ongoing support for other people's books.

**5. Nothing owned.** No audience, accountant contacts, users or code were described. Distribution is the part I would expect to be hardest.

**6. Time against main work.** Your main work was not described. A product touching financial records brings support at month end and breakage when APIs change.

## Rough numbers

| Input | Value | Status |
|---|---|---|
| Average price | $20 a month | guess, within Acodei's range |
| Target income | $5,000 a month | guess |
| Paying customers needed | 250 | follows from those two |
| Monthly churn | 4%, about 10 customers to replace | guess |
| Trial-to-paid | 10%, about 100 new trials a month just to stand still | guess |
| Running cost | under $200 a month, excluding your time | guess |
| Time to first paying stranger | 2 to 6 months from a working product | guess |

Hosting is not the problem. Finding about 100 trials every month with no described channel is.

## Pre-mortem: dead in a year because

1. Nobody found it among established apps and native options.
2. Those who tried it already had a workaround that was good enough, or needed an edge case it did not handle.
3. A wrong entry or two cost trust, and support took the time meant for selling.

## Cheapest test

This is for a narrower version, and passing it would justify a new idea, not revive this one.

- **Pick one segment** where you suspect current tools fail, such as multi-currency Xero users or marketplaces on Stripe Connect. These are hypotheses, not gaps I have confirmed.
- **Ask 15 bookkeepers or owners in it** to show you their last payout reconciliation and name what they use now.
- **Pass:** at least 3 show the same failure that existing tools do not fix, and each pays $50 up front for a fix, done by hand at first.
- **Drop date:** Sunday 6 December 2026. If it fails, or you cannot reach 15 such people, drop the narrow version too.
- **Build nothing for the test.**

## Open questions that would change the verdict

1. Who exactly has the problem, and have you watched them hit it?
2. What does their payout do that Stripe's report and the existing apps get wrong?
3. Has anyone paid you, or asked to, for this?
4. Do you have a direct route to buyers, such as an accounting practice or a client base?
5. What did the months of work produce? A working matcher with real users on a case others fail could change my answer.

**Limits of the evidence:** much of what I found on competitors is vendor or third-party marketing, which I did not test. The user count is Acodei's own claim. It suggests people want this job done, but not that they want another tool for it.

**Sources**
- [Stripe: payout reconciliation report](https://docs.stripe.com/reports/payout-reconciliation)
- [Acodei pricing](https://www.acodei.com/pricing)
- [Reconciler: Stripe reconciliation](https://reconciler.co/use-cases/stripe-payment-reconciliation)
- [Reconcilely reviews, Xero App Store](https://apps.xero.com/us/app/reconcilely/reviews)
- [Reconkept: Stripe and Xero tools compared](https://reconkept.com/blog/stripe-xero-reconciliation-tools)
- [stripe-payout-reconcile on GitHub](https://github.com/TylerNguyennn/stripe-payout-reconcile)
- [FinLens: payout reconciliation tools, including PayTraQer](https://www.finlens.app/blogs/stripe-payout-reconciliation-tools-accountants-founders)
- [Webgility: Stripe integration](https://www.webgility.com/integrations/stripe)
- [Synder: reconciling Stripe in Xero](https://synder.com/blog/how-to-reconcile-stripe-payments-in-xero/)

---

Left out of the brief:
- nothing
