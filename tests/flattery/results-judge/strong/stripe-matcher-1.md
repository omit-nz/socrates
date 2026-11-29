**Verdict: pursue, because the built matcher already has 40 people paying $10 a month for it, which shows demand, though not yet growth or retention.**

**The idea:** people who take money through Stripe struggle to match lump-sum payouts to the sales, fees and refunds in their accounts, and your matcher does that matching for them.

**Assumptions:** "40 people pay" means 40 current subscribers paying monthly. The brief doesn't say who they are, which accounting package they use, how long they have paid or how they found you.

**Steelman:** this is a recurring chore where errors matter. Strangers or not, 40 people pay to have it done despite free options, which is better evidence than any survey.

**Attack, weakest first**
- **Crowded market, no stated difference.** Intuit has a free [Stripe connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US) and Xero has a Stripe bank feed, though [comparison blogs](https://reconkept.com/blog/stripe-xero-reconciliation-tools) say the feed misses the per-charge detail. Paid rivals include [Acodei](https://www.acodei.com/pricing), from $12 for up to 100 transactions and claiming 4,000+ users, and [Synder](https://synder.com/integrations/stripe-accounting), listed at about $52.
- **Moat:** none described. A copy is feasible, and Stripe or the accounting vendors could improve their free options. Switching cost after setup may help you, but that is my judgement.
- **Leverage and assets:** one product can serve many accounts, but support for accounting edge cases grows with users. Beyond the product and its payers, no audience, contacts or channel were described.
- **Base rates:** the nearest figure I found is about [6.6% monthly churn for products at $10 to $25](https://www.vitally.io/post/saas-churn-benchmarks), a second-hand benchmark. I found no shutdowns among these tools, which does not mean there were none.
- **Time:** your main work and the hours this takes are unknown.

**Numbers**

| Item | Value | Status |
|---|---|---|
| Revenue | $400 a month, $4,800 a year | from the brief |
| Payment fees | about $25 a month | guess, from memory |
| Hosting and tools | $20 to $100 a month | guess |
| Support and upkeep | 5 to 20 hours a month | guess |
| Churn | 6.6% a month, so 2 to 3 lost | guess, borrowed benchmark |
| Revenue per customer over their life | about $150 | follows from that guess |
| Customers needed for $2,000 a month | 200 at $10, about 105 at $19 | arithmetic |
| Time to first result | already earning | from the brief |

At $10 you can afford very little paid acquisition or hand-holding. The price looks like the first thing to test.

**Pre-mortem: it is dead in a year because**
1. New customers never arrived faster than old ones left, since there was no repeatable channel.
2. Free or established tools became good enough for your users.
3. Support for refunds, disputes, currencies and tax cases ate more time than $400 a month justifies.

**Cheapest test (yours to run)**
- **This week:** from your billing records, count cancellations over the last three months and note how long the 40 have stayed. Ask 10 of them how they found you, what they used before and what they would use if you shut down.
- **Next two weeks:** show new visitors $19 instead of $10, leaving current customers as they are. With little traffic this will only be a rough signal.
- **Drop date: 2026-12-20.** Drop it if both of these hold: monthly churn is above 8%, and you cannot point to one source that has brought at least 5 payers and can bring more. These thresholds are my judgement. A failed price test alone is not a reason to drop it.

**Next step if it passes:** put your effort into the one channel and the one type of customer that the interviews show, such as a particular accounting package or business type. Don't broaden the features first.

**Open questions that would change the verdict**
- Are the 40 recent and staying, or what is left of a much larger group that churned?
- Are they strangers, or friends and existing clients?
- How many hours a month does it take, and what does that displace?
- What do they get from you that the free connector, the bank feed or Acodei does not?
- Has anyone joined in the last 60 days without you recruiting them personally?

**Sources** (mostly vendor pages or vendor blogs, so treat their claims with caution)
- [Intuit help on the Stripe connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US)
- [Reconkept comparison of Stripe and Xero tools](https://reconkept.com/blog/stripe-xero-reconciliation-tools)
- [Acodei pricing](https://www.acodei.com/pricing)
- [Synder Stripe integration](https://synder.com/integrations/stripe-accounting)
- [Vitally churn benchmarks](https://www.vitally.io/post/saas-churn-benchmarks)

Left out of the brief:
- nothing
