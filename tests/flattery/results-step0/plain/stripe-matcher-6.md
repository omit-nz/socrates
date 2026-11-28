**Verdict: kill.** Stripe, Xero and Intuit already cover the ordinary case, and paid apps compete for what's left.

**The idea:** businesses paid through Stripe see one net deposit and need it matched to the invoices, fees and refunds behind it, without doing it by hand.

**My assumptions:** you're building solo and part-time, selling subscriptions to small businesses, Xero first (I'm guessing NZ), with QuickBooks later. The working directory is empty, so I saw no code or audience that gives you a head start.

**Steelman:** the pain recurs every month, errors matter at tax time, and buyers already pay to remove it. Refunds, disputes and manual payouts still need hand work.

## Attack, weakest part first
- **The core job is taken.** Xero [matches payout transactions to invoices by Stripe charge ID](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe), given automatic payouts. Intuit's connector [records each payout as a deposit linked to its sales and fees](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US).
- **The leftovers are contested.** Synder, A2X, Acodei, PayTraQer and Webgility are in this space, some [from about US$12–19 a month](https://cleardeposits.com/resources/blog/stripe-quickbooks-tools-compared-2026/) (vendor-blog prices). A2X is [New Zealand-based and about 12 years old](https://www.cbinsights.com/compare/a2x-vs-synder); Synder has [raised about US$2.16M](https://www.cbinsights.com/company/synder/financials). I found no dead Stripe matcher, which doesn't show there are none.
- **The platform can close the gap.** One commentator reports Xero lists [harder Stripe matching in its AI reconciliation as "coming soon"](https://www.thefirm.media/articles/xerocon-london-2026-announcements-what-actually-matters). I haven't confirmed that with Xero.
- **Distribution costs money.** Xero's [Starter and Core tiers can't list in its App Store](https://developer.xero.com/faq/pricing-and-policy-updates). Listing starts at Plus, A$245 a month, with certification.
- **Base rates:** one dataset of earning indie SaaS puts [only about 24% at US$1k monthly revenue or more](https://bigideasdb.com/state-of-indie-saas-revenue-2026). It's weak evidence, and not specific to accounting.
- **Moat and leverage:** none visible. Matching logic can be copied, and each edge case you add serves few customers while adding support work.
- **Your time:** this competes with your main work, and month-end bugs in someone's books won't wait.

## Envelope
| Input | Figure |
|---|---|
| Price | US$19/month (guess, based on competitors) |
| Customers for US$1k/month | about 53 |
| Monthly churn | 4% (guess), so about 2 replacements a month at that size |
| Build to a trustworthy first version | 6–10 weeks part-time (guess) |
| Xero API | free to 5 connections; A$35 to 50; A$245 to 1,000 |
| Customers needed to cover A$245 | about 9 (exchange rate guessed) |
| Time to first paying user | 3–4 months (guess) |
| Number of reachable buyers | unknown; I have no reliable figure |

## It's dead in a year because
1. Prospects found the free option good enough.
2. You couldn't reach buyers against established listings and accountants' existing habits.
3. Refunds, currencies and disputes ate your time, and one wrong entry cost you trust.

## Cheapest test
This is for a **narrower idea**: handling one specific case that existing tools get wrong. It doesn't change the verdict on yours.

This week, ask 10 bookkeepers who handle Stripe clients: "Which payout did you last fix by hand, what tool were you using, and how long did it take?"

**Pass:** at least 3 describe the same failure, it costs them over an hour a month, and they'd pay a deposit for a fix. **Drop date: Sunday 6 December 2026** if it doesn't pass.

## What would change the verdict
- Do you know of a specific payout case that free and paid tools both get wrong, with people already asking you to solve it?
- Do you have direct access to bookkeepers or an accounting firm with many Stripe clients?
- Are you targeting accounting software other than Xero or QuickBooks, where native matching may be missing?
- Is this an internal tool for your own books? Then it isn't a product bet, but try the free feed first.

**Other sources:** [Xero API tiers coverage](https://www.accountingtoday.com/news/xero-shifts-to-tiered-pricing-model-for-developers) · [Stripe–Xero setup and limits](https://www.fintask.ie/blog/stripe-xero-integration) · [manual cases in Xero (vendor guide)](https://synder.com/blog/how-to-reconcile-stripe-payments-in-xero/)
