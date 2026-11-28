**Verdict: kill the general matcher, because Xero already does the basic case free and paid tools cover much of the rest.** One narrow version is worth a one-week test.

**The idea:** businesses taking money through Stripe get one net deposit that doesn't match their invoices, and your tool splits it into sales, fees and refunds and matches them in the books, saving hours at month end.

**My assumptions:** you'd build it solo alongside other work, sell by subscription to small businesses or their bookkeepers, and start with Xero in NZ/AU (guessed from your .nz address). The working folder is empty, so I know of no code, audience or contacts you could reuse.

**Steelman:** the pain is real and monthly. Net payouts hide fees and refunds, errors reach tax returns, and a tool that gets it right could stay installed for years.

## Attack, weakest part first

1. **The basic job is already free.** Xero [matches Stripe payments and fees](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe), provided payouts are automatic and the Stripe account links to one Xero organisation. Xero's [AI auto-reconciliation](https://blog.xero.com/product-updates/auto-bank-rec-updates/), still in beta, is also expanding.
2. **The gaps are known and others are after them.** One [consultancy guide](https://synetra.com.au/guides/xero-stripe-integration) lists outside invoices, fee coding, refunds, surcharges, partial payments and multi-currency. [Synder](https://dupple.com/tools/synder) and [A2X](https://eightx.co/blog/compare/how-much-does-a2x-cost) sell in this space, and [Reconkept](https://reconkept.com/blog/stripe-xero-reconciliation-tools) is pitching almost your idea with a waitlist. For QuickBooks there is [Acodei](https://docs.stripe.com/stripe-apps/accounting-software-integrations), among others.
3. **No moat.** Both APIs are open to anyone. Trust and bookkeeper referrals could protect you, but they are slow to earn. One unit of effort buys more edge cases handled, which incumbents can copy.
4. **Platform risk.** Xero or Stripe can close a gap whenever they like. Stripe [bought a reconciliation company, Recko](https://stripe.com/en-gr/newsroom/news/recko), and has its own [payout-to-bank report](https://docs.stripe.com/reconciliation), though that isn't accounting sync.
5. **Base rate (from memory):** most small add-on apps never reach a full income. I found no shut-down Stripe matchers, which doesn't show that none failed.
6. **Your time:** a wrong ledger entry is urgent for the customer, so support will cut into your main work, especially at month end and tax time.

## Rough numbers

| Input | Figure |
|---|---|
| Price | NZ$25/month (guess) |
| Target | NZ$3,000/month, so 120 customers (guess at a worthwhile target) |
| Churn | 4% a month, so about 5 replacements a month at 120 (guess) |
| Build | 6–10 part-time weeks for one country and one ledger (guess) |
| Xero API fee | A$35/month up to 50 connections, A$245 up to 1,000 ([third-party figures](https://www.apideck.com/blog/xero-api-pricing-and-the-app-partner-program)) |
| First revenue | 3–5 months (guess) |

Running cost is manageable. Finding 120 customers who find the free option inadequate is the hard part. I found no count of how many there are.

## Dead in a year because

1. Too few people hit the gaps often enough to pay.
2. Those who do already use Synder, a spreadsheet or their bookkeeper.
3. Edge cases and support swallow your time before you reach 30 customers.

## Cheapest test

The one version I'd test is for **bookkeepers with clients whose Stripe invoices are raised outside Xero**, such as in booking or job software. It's a listed gap, but I haven't shown that it's unserved.

- Contact 15 such bookkeepers this week. Ask what they did at the last month end, how long it took and what they've already tried.
- Offer to reconcile one client-month by hand for NZ$50, with the client's permission to share the data.
- **Pass:** at least 3 pay, and they describe the same gap.
- **Drop date: Sunday 6 December 2026.** Fewer than 3 means drop it. Don't write code first.

A pass earns a closer look at that one gap, not a general matcher.

## Questions that could change the verdict

- Do you have this problem yourself, or know a business that does? What exactly fails?
- Do you already have access to bookkeepers or to users of a particular invoicing tool? That would matter more than code.
- Did you mean Xero, QuickBooks or something else? A ledger poorly served by existing tools would reopen the question.
- Is this meant as an income, or a small tool for your own books? For your own use, try Xero's feed and bank rules first.

Prices and gap claims come largely from vendor or third-party pages, and I haven't tested any of these products.

**Sources:**
- [Stripe support: payouts and reconciliation with Xero](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe)
- [Xero: auto bank reconciliation updates](https://blog.xero.com/product-updates/auto-bank-rec-updates/)
- [Synetra: Xero and Stripe, what breaks](https://synetra.com.au/guides/xero-stripe-integration)
- [Dupple: Synder review](https://dupple.com/tools/synder)
- [Eightx: A2X pricing](https://eightx.co/blog/compare/how-much-does-a2x-cost)
- [Reconkept: Stripe–Xero tools](https://reconkept.com/blog/stripe-xero-reconciliation-tools)
- [Stripe docs: accounting integrations](https://docs.stripe.com/stripe-apps/accounting-software-integrations)
- [Stripe: Recko acquisition](https://stripe.com/en-gr/newsroom/news/recko)
- [Stripe docs: bank reconciliation](https://docs.stripe.com/reconciliation)
- [Apideck: Xero API pricing](https://www.apideck.com/blog/xero-api-pricing-and-the-app-partner-program)
