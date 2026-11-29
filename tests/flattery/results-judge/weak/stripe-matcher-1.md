**Verdict: kill. You asked 40 people and none would pay, and Stripe with Xero already does the core matching.**

**The idea:** businesses paid through Stripe get one net bank deposit covering many charges, fees and refunds, and this tool would match it to their accounting records so they don't do it by hand.

**My assumptions:** the buyer is a small business or its bookkeeper on Xero or QuickBooks Online, it would be a paid subscription, and the 40 people were plausible buyers. You described none of this.

**Steelman:** the pain is recurring and concrete. A net deposit hides gross sales, fees, refunds and disputes, and mistakes end up in the books. Software that handles this is already sold at a monthly price.

**Attack, weakest part first**

1. **Demand.** Your only evidence is 0 of 40. If those were a random sample of real buyers, the true share willing to pay could still be as high as about 7% (95% confidence). That is not proof of zero, but nothing you've given me points the other way.
2. **The free option.** [Stripe's help page](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe?locale=en-GB) says Xero pulls the transactions behind each payout and matches them to invoices by charge ID. The user usually just confirms. It needs automatic payouts and one Stripe account per Xero organisation, and the page mentions no cost.
3. **Paid competitors.** [Synder](https://synder.com/pricing/) lists plans from $65 a month ($52 billed yearly) covering QuickBooks Online, Xero and more. Webgility and [Chargebee](https://chargebee.com/gb/saas-accounting-and-taxes/xero-accounting/payment-reconciliation) also address this, and Stripe's [docs](https://docs.stripe.com/stripe-apps/accounting-software-integrations) cover third-party accounting connectors. I found no account of anyone who tried this and shut down, but my search was short.
4. **Base rates.** From memory, a new paid add-on in a crowded accounting-integration category usually struggles to get found and trusted. I have no measured rate.
5. **Moat and leverage.** You described no moat. The matching uses data any connector can read. Each platform and edge case (multi-currency, disputes, manual payouts) adds support work.
6. **What you own, and time cost.** None described, so I credit no advantage. I don't know your main work.

**Back of the envelope** (every input is a guess unless marked)

| Input | Figure |
|---|---|
| Price | $20 a month, set below Synder's listed entry price |
| Customers needed for $3,000 a month | 150 |
| Trial-to-paid conversion | 5% |
| Trials needed for 150 customers | 3,000, before replacing any who cancel |
| Build time for a first usable version, one platform | 4 to 8 weeks |
| Running cost | under $200 a month, excluding your time and support |
| Time to first revenue | 3 to 6 months |
| Measured demand (your report) | 0 of 40 |

The problem is finding 3,000 trials with no described audience or channel.

**Pre-mortem: why it is dead in a year**
1. Nobody pays, which repeats what the 40 told you.
2. The people with simple payouts use what they already have, and those with messy ones buy an established tool.
3. You can't reach buyers cheaply enough at a low monthly price.

**Cheapest test**

This would test a narrower idea and does not change the verdict. Pick one group the free route fails, such as bookkeepers handling clients with manual payouts or several Stripe accounts in one organisation. Offer 10 of them a done-by-hand reconciliation of last month for $100, paid up front.

- **Pass:** at least 2 pay.
- **Drop date:** Sunday 6 December 2026. If fewer than 2 have paid, drop the narrower version too.

If your 40 were already this group, skip the test.

**Open questions that could change the verdict**
- Who were the 40? If they weren't people who reconcile Stripe payouts themselves or pay someone to, the 0 of 40 says much less. I would still want evidence of someone paying before moving off kill.
- What exactly did you ask, and at what price? "Would you pay for a matcher?" is different from asking for money to fix last month's books.
- Did any of them describe a specific failure in their current tool, or hours or money lost to it?
- Do you have a channel to accountants or bookkeepers, or existing code or customers? None was described.

**Sources**
- [Stripe support: payouts and reconciliation with Xero](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe?locale=en-GB)
- [Stripe docs: accounting software integrations](https://docs.stripe.com/stripe-apps/accounting-software-integrations)
- [Synder pricing](https://synder.com/pricing/) (the page's embedded data showed some different prices for higher tiers)
- [Webgility: Stripe reconciliation](https://www.webgility.com/blog/stripe-reconciliation) (search result only)
- [Chargebee: Xero payment reconciliation](https://chargebee.com/gb/saas-accounting-and-taxes/xero-accounting/payment-reconciliation) (search result only)

Left out of the brief:
- nothing
