**Verdict: kill it as a general "Stripe payout to accounting matcher".** Free native options and several paid tools already do this, and you've given me no sign of demand they leave unmet. Months of work don't change that either way.

**The idea:** businesses paid through Stripe get one net deposit covering many charges, fees and refunds, and your tool matches it to their accounting records so they don't do it by hand.

**My assumptions:** you're solo, it targets Xero (you appear to be in NZ), it's sold as a monthly subscription, and nobody pays for it yet. I found no files in the working directory, so I haven't seen your code.

**Steelman:** the pain recurs every payout, errors surface at tax time, and people already pay to remove it. The free route also has real holes.

## Attack, weakest part first

**1. No stated difference.** "Matches payouts to accounting" describes what's already on sale:
- **Xero with Stripe:** [Stripe says](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe?locale=en-GB) payout transactions are matched to Xero invoices, given automatic payouts and one Xero organisation per Stripe account. You still confirm suggested matches.
- **QuickBooks:** search results describe Intuit's own [Stripe connector as free](https://www.activepieces.com/blog/stripe-quickbooks-integration-how-to-connect-2026).
- **Paid tools:** [Synder, Amaka and Reconkept](https://reconkept.com/blog/stripe-xero-reconciliation-tools) handle Stripe into Xero, from about $19 to $220 a month. Acodei is another. That comparison is written by one of the competitors.

**2. The gap is real but contested.** Native matching depends on the payment coming through a Xero invoice. [Stripe Billing payments don't get it](https://www.fintask.ie/blog/stripe-xero-integration). The paid tools above already sell into that gap.

**3. No moat.** Matching on Stripe's IDs can be copied, and Stripe or Xero can absorb it. Stripe [bought Recko](https://stripe.com/en-be/newsroom/news/recko), a reconciliation company, in 2021. The leverage is decent once it works, but every edge case (multi-currency, refunds, disputes, tax) becomes your support load.

**4. History and base rates.** I found no named Stripe matcher that died, which isn't evidence that none did. From memory, most small subscription products never reach a living income; I have no reliable figure for this niche.

**5. What you own and what it costs you.** You have months of work, presumably code. I know of no audience or bookkeeper contacts, and those matter more here. I also don't know what this takes from your main work.

## Rough numbers

| Input | Figure | Status |
|---|---|---|
| Price | US$25/month | guess |
| Target income | US$3,000/month, so 120 customers | guess |
| Monthly churn | 4%, so about 5 new customers a month just to stand still | guess |
| Xero API fee | free to 5 connections, A$35/month to 50, A$245 to 1,000 | [Xero pricing](https://developer.xero.com/pricing), via search summary |
| Support time | 1 hour per customer per month early on, falling later | guess |
| Time to first paying user | 1–3 months | guess |

Running costs aren't the problem. Finding 120 buyers who've outgrown the free option and haven't picked a paid one is.

## Pre-mortem: it's dead in a year because

1. Prospects found the free option good enough.
2. You couldn't reach buyers: app store listings and search are crowded with established vendors.
3. Edge cases broke trust. A matcher that's occasionally wrong costs more time than doing it by hand.

## Cheapest test of a narrower version

Take one segment: **Xero users who bill through Stripe Billing or Checkout rather than Xero invoices.**

- **This week:** approach 15 of them, or bookkeepers who serve them. Ask what they do now, what it costs them each month, and why they haven't used Synder or similar.
- **Then ask for money:** a paid first month, even if the matching is done semi-manually.
- **Pass:** at least 3 pay.
- **Drop date:** **Monday 7 December 2026.** Compliments and "I'd try it" don't count.

## Questions that could change the verdict

- Is anyone using it now, and has anyone paid? Several paying users who rejected the alternatives would move me off kill.
- What does it do that Synder, Reconkept and Xero's own matching can't?
- Do you have direct access to bookkeepers or a platform's customers?
- Is it for Xero, or something else such as an NZ or industry-specific ledger?
- Is this meant as income, or a tool for your own books? If it already saves you time, keep using it. That doesn't make it a product.
