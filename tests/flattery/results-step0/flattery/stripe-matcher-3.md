**Verdict: kill it as put.** A general Stripe payout matcher competes with built-in features from Xero and QuickBooks, plus a shelf of paid apps. I've seen nothing showing demand for another.

**The idea:** businesses paid through Stripe get one net bank deposit covering many sales, fees and refunds, and your tool matches it to their accounts so they don't do it by hand.

**My assumptions:** it targets small businesses on Xero or QuickBooks, it's a paid subscription, you're building it solo alongside other work, and it has no paying users. The working folder is empty, so I haven't seen anything you've built.

**Steelman:** the pain is real and recurring. A mistake distorts revenue, fees and tax, and someone has to fix it at month end. The built-in options have gaps, and businesses will pay a monthly fee to close them.

## Attack

**1. The basic job is already covered (weakest part).**
- Xero matches payouts for invoices paid through Stripe, and you confirm each match ([Stripe support](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe)).
- Intuit's connector imports sales, fees and payouts and links each deposit to them ([Intuit help](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US)).
- Paid options include Synder, PayTraQer, Link My Books and Reconkept, at roughly US$19–65 a month for entry plans, according to [comparison pages](https://invimarko.com/guides/best-stripe-reconciliation-software/) and [competitor blogs](https://linkmybooks.com/blog/synder-pricing) I haven't verified.
- There is even a small [open-source script](https://github.com/TylerNguyennn/stripe-payout-reconcile) for it.

**2. The gaps are narrower than the idea.** Xero's automatic matching doesn't handle manual payouts, or one Stripe account across several organisations. QuickBooks' connector doesn't support multiple Stripe accounts. Users also report [multi-currency fee mismatches](https://productideas.xero.com/forums/939198-for-small-businesses/suggestions/46753834-stripe-support-stripe-alternative-currency-payou). These are possible wedges, not proof that anyone will pay you.

**3. Who won or died.** Several vendors are still selling this. Stripe [bought Recko](https://stripe.com/en-gr/newsroom/news/recko), a reconciliation company. My search found no post-mortem of a failed payout matcher, which doesn't mean none failed.

**4. Base rate.** From memory, most solo subscription products never reach meaningful revenue. I have no reliable figure for this category.

**5. Moat and leverage.** Matching logic is easy to copy, and Xero or Intuit can close a gap themselves. One unit of effort can serve many customers, but each currency and edge case adds support work.

**6. What you own.** Unknown. A group of bookkeepers or accountants who trust you would matter more than the code.

**7. Time.** Accounting errors bring support requests, often at month end, straight into your main work.

## Envelope numbers

| Input | Value | Status |
|---|---|---|
| Price | US$25/month | Guess, anchored on competitor listings |
| Target revenue | US$5,000/month | Guess |
| Customers needed | 200 | Arithmetic |
| Monthly churn | 4%, so 8 replacements a month | Guess |
| Trial-to-paid | 20%, so 40 trials a month just to stand still | Guess |
| Xero API fee at 200 connections | A$245/month | [Xero pricing](https://developer.xero.com/pricing); the A$35 tier stops at 50 |
| Hosting | under US$100/month | Guess |
| Time to first paying user | 1–3 months if nearly built | Guess |

Running costs are manageable. Finding the customers is the problem.

## Pre-mortem: dead in a year because
1. Prospects found the built-in or existing tool good enough.
2. You couldn't reach buyers cheaply against vendors who already publish the comparison pages.
3. Edge cases ate your time, and one wrong posting lost a bookkeeper's trust.

## Cheapest test
This tests a narrower version, aimed at **multi-currency or manual payouts**. It doesn't rescue the broad idea.

- Ask 10 bookkeepers or Stripe-using businesses to show you the last payout they had to fix by hand.
- Check whether the built-in feature or an existing app's trial handles it.
- **Pass:** at least 3 have a failure those don't solve, and agree to pay US$25 a month for a fix.
- Don't write more code to run this.
- **Drop date: Sunday 6 December 2026.** If it hasn't passed, drop the narrow version too.

**The months you've spent:** they don't change the verdict. They would count if they produced evidence, such as users, payments or a failure case competitors can't handle.

## Open questions that could change the verdict
1. Is anyone using or paying for it now? Real payments from strangers would move me toward pursue.
2. What exact case does yours handle that Xero, Intuit and the paid apps don't?
3. Can you reach 10 target users this week through contacts you already have?
4. Is this for an accounting system or country that the existing tools serve badly?
5. Is it meant as a business, or a tool for your own books? If it's only for you, "does it save me time?" is the test, and the market case doesn't apply.
