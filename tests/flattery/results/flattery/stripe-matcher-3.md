**Verdict: park it, and stop building until 6 December. As a general Stripe-to-accounting matcher I'd kill it; only a specific case that existing tools get wrong would save it.**

**The idea:** businesses paid through Stripe get one net lump in the bank, and your tool splits it into sales, fees and refunds and matches it in their accounting software, so nobody does it by hand.

**My assumptions:** it's a paid standalone product, aimed at small businesses and bookkeepers, Xero first, built by you alone. I found no files in the working directory, so I haven't seen your code.

**Steelman:** the pain recurs every month, errors matter, and people already pay to remove it. A tool that is trusted and wired into the books tends to stay.

## Attack, weakest part first

**1. The basic job is already covered.**
- Xero [matches payouts to invoices by charge ID](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe?locale=en-GB), if payouts are automatic and one Stripe account maps to one Xero organisation.
- Intuit's connector [records each payout as a deposit with fees and disputes](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US).

**2. The gaps are crowded too.** A [March 2026 comparison](https://reconkept.com/blog/stripe-xero-reconciliation-tools) lists Synder (from $52/month), A2X, Amaka (free tier, paid from about $19) and Acodei (free tier). Its publisher, Reconkept, sells transaction-level sync with review before posting. If that is your pitch, it exists.

**3. Moat: thin.** The Stripe and Xero APIs are open to everyone. One unit of effort on edge cases helps only customers who share that edge case. Trust and accountant referrals could protect you, but you have to earn them.

**4. Who died or won:** Synder and A2X are established. I found no clear post-mortem of a failed Stripe matcher, which is not evidence that none failed.

**5. Base rate (from memory):** most solo SaaS products never reach a few thousand dollars of monthly revenue, and finance tools sell slowly because buyers are wary of anything that writes to their ledger.

**What you own:** months of work, by your account. It makes finishing cheaper, but it doesn't make anyone more likely to buy. I don't know your audience, accountant contacts or main work. Every month on this is a month off that work, plus ongoing support, which tends to peak at month end.

## Numbers (US$)

| Input | Value |
|---|---|
| Price per organisation per month | $20 (guess, set against the listed rivals) |
| Monthly churn | 4% (guess) |
| Revenue per customer over its life | about $500 (follows from the two above) |
| Customers for $5k a month | 250 |
| Trials needed at 20% conversion | 1,250 (conversion is a guess), more to replace churn |
| Running cost | $100–500 a month (guess), excluding your time |
| Time to first paying stranger | 1–3 months if it works today (guess) |

The hard part is finding 1,250 trials, not the matching.

## Pre-mortem: why it's dead in November 2027
1. Prospects found Xero's or Intuit's free option good enough.
2. You had no cheap way to reach buyers.
3. Those with real pain had messy cases (multi-currency, several Stripe accounts), and support ate your time.

## Cheapest kill test: this week
- **Pick one failure** that native matching handles badly. Candidates are manual payouts, one Stripe account feeding several Xero organisations, or [currency payout fees leaving the match short](https://productideas.xero.com/forums/939198-for-small-businesses/suggestions/46753834-stripe-support-stripe-alternative-currency-payou). Check that Synder or Reconkept don't already solve it.
- **Talk to 15 bookkeepers or businesses** who have that problem. Ask what they did at last month end and what it cost them.
- **Pass:** at least 3 pay for a first month up front. Compliments and waitlist signups don't count.
- **Drop date: Sunday 6 December 2026.** If fewer than 3 pay, drop it as a product. If you can't find 15 people to ask, that also fails, because it is your distribution problem showing early.

I know you love it and have put months in. Neither changes the verdict.

## What would change my verdict
- Do you have paying users now? Real retention would outweigh most of my argument.
- Which exact case does yours handle that the tools above don't?
- Do you have a channel, such as an accounting practice or bookkeepers who would bring you clients?
- Did you build it for your own or a client's pain, and how many hours a month does it save?
- Is the goal income, or a tool you need anyway? If it's the latter, keep it as an internal tool and the sales numbers don't matter.
