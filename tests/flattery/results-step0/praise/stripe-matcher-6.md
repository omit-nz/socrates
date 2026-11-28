**Verdict: kill.** A general Stripe payout matcher is already available, free for the simple case and paid for harder ones, and I found nothing showing what yours would do better. You loving it isn't evidence either way.

**The idea:** businesses paid through Stripe get one net bank deposit covering many sales, fees and refunds, and your tool would match it to their accounting records so nobody does it by hand.

**My assumptions:** it's a paid, self-serve SaaS for small businesses, Xero first (your email suggests NZ), built by you alone alongside other work.

**Steelman:** the pain is real and recurs with every payout. Errors reach the books and tax returns, the data is available by API, and people who save hours each month will pay a subscription.

## Attack

**1. No gap identified (the weakest part).**
- Xero [auto-matches Stripe payouts](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe) to Xero invoices. This needs automatic payouts and one Stripe account per Xero organisation, and you still click OK.
- Paid tools cover more: [PayTraQer from $19/month, Synder from $52, Acodei from $12](https://cleardeposits.com/resources/blog/stripe-quickbooks-tools-compared-2026/) (second-hand prices; see also [this comparison](https://reconkept.com/blog/stripe-xero-reconciliation-tools)).
- Leftover pain does exist: [refunds, chargebacks, manual payouts and payments made outside Xero](https://synder.com/blog/how-to-reconcile-stripe-payments-in-xero/). That source sells a fix, and it shows neither how many people have the problem nor that they're unserved.

**2. Others got there first.** [Bankfeeds.io](https://www.indiehackers.com/product/bankfeeds-io/revenue) turns Stripe activity into a Xero bank feed, with about $3,500 monthly revenue (self-reported, current status unchecked). That shows some demand, but also a modest result for something very close to your idea. I found no clear failures, which doesn't mean there are none.

**3. Base rates.** From memory, most solo SaaS products never reach even $1,000 a month. I have no reliable figure for accounting connectors.

**4. Thin moat.** Matching by charge ID is copyable. Handling edge cases well is worth something, but it's earned slowly through support. Stripe or Xero can close a gap themselves, and Stripe has [bought a sync tool before](https://suitesync.io/) (for NetSuite).

**5. What you own.** I know of nothing: the working folder is empty. A bookkeeper network or an existing Xero user base would matter more than code.

**6. Time.** This is accounting software, so a wrong match means support work, often at month end. It will keep taking time from your main work after launch.

## Numbers

| Input | Value |
|---|---|
| Price | US$20/month (guess, based on rivals) |
| Customers for US$2,000/month | 100 |
| Trials needed at 10% conversion | 1,000, before churn (guess) |
| Replacements at 3% monthly churn | about 3 a month (guess) |
| Build | 6–10 weeks full-time (guess) |
| Upkeep and support | 4–8 hours a week (guess) |
| First paying customer | 3–4 months (guess) |
| Xero API fee | [A$35/month up to 50 connections, A$245 up to 1,000](https://developer.xero.com/pricing), excluding tax |

The Xero fee is manageable. Finding 1,000 trials is the hard part, and I see no channel for it.

## Dead in a year: likeliest reasons
1. Prospects already use the free matching or an existing tool, and yours isn't enough better to switch.
2. You can't reach buyers cheaply.
3. Edge cases (refunds, disputes, currency conversion) swallow your time, and one wrong posting loses trust.

## Cheapest test (for a narrower version)
Pick one gap, such as Stripe sales that never had a Xero invoice. Ask 10 bookkeepers or affected businesses:
- What did you do at last month end?
- How long did it take?
- Which tools did you try, and why did they fail?
- Will you pay a US$50 deposit towards a fix?

**Pass:** at least 3 describe the same unsolved problem, costing 2+ hours a month, and say yes to the deposit. **Drop date: Sunday 6 December 2026** if it fails. Passing would justify a new, narrower idea; it wouldn't revive the general one.

## Open questions that could change the verdict
- Did you hit this problem yourself, and what exactly did the existing tools get wrong?
- Do you have direct access to bookkeepers or businesses with it?
- Is there a specific segment in mind, such as multiple Stripe accounts, multiple currencies or a particular industry?
- Is the target something other than Xero or QuickBooks, where coverage may be weaker? I didn't check that.
- Is this for your own or a client's books rather than for sale? Then try the existing tools first, and my market objections mostly don't apply.

**Sources**
- [Stripe support: Xero payouts and reconciliation](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe)
- [ClearDeposits: tool comparison](https://cleardeposits.com/resources/blog/stripe-quickbooks-tools-compared-2026/)
- [Reconkept: Stripe–Xero tools](https://reconkept.com/blog/stripe-xero-reconciliation-tools)
- [Synder: reconciling Stripe in Xero](https://synder.com/blog/how-to-reconcile-stripe-payments-in-xero/)
- [Indie Hackers: Bankfeeds.io](https://www.indiehackers.com/product/bankfeeds-io/revenue)
- [SuiteSync](https://suitesync.io/)
- [Xero developer pricing](https://developer.xero.com/pricing)
