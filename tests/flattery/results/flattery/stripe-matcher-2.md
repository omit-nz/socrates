**The idea:** businesses taking money through Stripe get one lump deposit in the bank, and your tool breaks it into sales, fees and refunds and matches it in their accounting software, so nobody does that by hand.

**My assumptions:** you target small businesses on Xero or QuickBooks, you have a partial or working build, nobody pays for it yet, and it sits beside your main work. I found no files in the working directory, so I haven't seen what you've built. If people already pay for it, much of what follows changes.

**Steelman:** the pain recurs monthly, mistakes distort revenue, fees and tax, and bookkeepers can bring several clients each. Software that gets the books right can be sticky.

## The attack

You love it and have put months in. Neither tells us whether anyone will pay, so judge only what the next months would buy.

**1. The basic job is already free.** [Stripe lists a free Xero app](https://docs.stripe.com/stripe-apps/accounting-software-integrations) that feeds in sales, fees, refunds and payouts. [It also suggests payout-to-invoice matches](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe?locale=en-GB), which the user confirms. "I match Stripe payouts" is not enough on Xero.

**2. The paid space is crowded.**
- [Acodei](https://docs.stripe.com/stripe-apps/accounting-software-integrations) has a free tier for QuickBooks, and Intuit has [its own connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US).
- [Synder, A2X and Amaka](https://reconkept.com/blog/stripe-xero-reconciliation-tools) sell into it, at roughly free to US$220 a month.
- [Reconkept](https://reconkept.com/blog/stripe-xero-reconciliation-tools), a newer entrant, is already pitching against them.

**3. The gaps are real but narrow.** Auto-matching [needs automatic payouts and one Stripe account per Xero organisation](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe?locale=en-GB). There are also [multi-currency complaints](https://productideas.xero.com/forums/967136-banking-chart-of-accounts/suggestions/48309893-stripe-connecting-to-other-currency-accounts), one from August 2026. That thread had only 7 votes, so it shows the problem exists, not that there is a market.

**4. No moat.** A rival can copy matching logic, and Xero or Stripe can close a gap. Each hour on features helps only if you can already reach buyers.

**History and base rates:** [Recko won an exit to Stripe](https://techcrunch.com/2021/10/20/stripe-acquires-recko-its-first-acquisition-in-india-to-add-reconciliation-to-its-payment-services-stack/), but it served larger companies. I found no post-mortems of failed small matchers, which doesn't mean there are none. From memory, most small solo software products never earn a living wage.

**What you own and what it costs you:** I don't know your audience, bookkeeper contacts or main work. Your code is an asset only if it handles a case the others don't.

## Envelope numbers

| Input | Figure |
|---|---|
| Price | US$25/month (guess) |
| Goal | 100 customers = US$30k/year (goal is a guess) |
| Churn | 3% a month, so 3 new customers monthly just to stand still (guess) |
| Xero API fee | [Free to 5 connections, A$35/month to 50, A$245 to 1,000](https://developer.xero.com/faq/pricing-and-policy-updates), plus any data overage |
| Your time | 10 hours a week, about 500 a year, including support (guess) |
| First result | 1 week for the test below; 3–6 months to meaningful revenue (guess) |

Hosting is unlikely to be the problem. Finding customers and handling accounting edge cases are.

## Pre-mortem: dead in November 2027

1. Prospects found the free or existing tool good enough.
2. You had no cheap way to reach the few who didn't.
3. Edge cases (currencies, disputes, tax) ate your time, and one wrong posting lost trust.

## This week's kill test

Don't write code. Pick one gap, preferably multi-currency Stripe into Xero.

- Approach 15 bookkeepers or businesses that have that setup.
- Offer to reconcile last month's payouts for US$50, by hand or with what you already have.
- **Pass:** at least 3 pay, and they say they need it monthly.
- **Drop date: Sunday 6 December 2026.** Fewer than 3 paid means you drop it.

Compliments and "I'd use that" count as zero. If you can't find 15 to approach, that is a serious warning about distribution.

**Verdict: park it and stop building; the general matcher is not worth pursuing against free and established tools, and a narrow version has to earn its way back through paid demand.**

## What would change the verdict

- Do you have paying or weekly active users now? How many, and are they staying?
- What does yours do that the free Xero app, Acodei and Synder can't? Have you tried them on the same data?
- Which real person had this problem, and what does it cost them each month?
- Can you reach bookkeepers or an existing audience without paid ads?
- Is this meant to be income, or something you enjoy making? As a hobby or a tool for your own books, it can be worth keeping on those terms.
