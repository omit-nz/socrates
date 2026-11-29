**Verdict: park it. Stop building today and give it until Friday 11 December to show that someone will pay. As a general Stripe-to-Xero matcher, I would kill it.**

**The idea, as I read it:** businesses taking money through Stripe lose time matching each lump-sum payout to the invoices, fees and refunds behind it, and your tool does that matching in their accounting system.

**My assumptions:** you're solo and in New Zealand, you target Xero, you mean to sell it, and nobody pays for it yet. The folder I ran in is empty, so I haven't seen your code.

**Steelman:** the pain recurs every month, errors matter, and bookkeepers can bring several clients each. Xero's built-in matching has conditions, and messy cases fall through to manual work.

## Attack, weakest part first

**1. The basic job is already done for free.** [Stripe's help page](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe) says Xero matches a payout's transactions to Xero invoices by charge ID, and records fees on paid online invoices. What's left is the edges:
- manual payout schedules
- one Stripe account connected to several Xero organisations
- sales that don't start as Xero invoices, such as Stripe Billing

**2. The edges are taken too.** These prices come from competitors' blogs, so treat them as rough:
- [Synder](https://reconkept.com/blog/stripe-xero-reconciliation-tools): from US$52 a month, syncing charges, fees, refunds and payouts.
- [Amaka](https://reconkept.com/blog/stripe-xero-reconciliation-tools): free tier, paid from about US$19.
- [Reconkept](https://reconkept.com/blog/stripe-xero-reconciliation-tools): a newer entrant pitching review-before-posting for Stripe to Xero.
- QuickBooks has [Intuit's free connector](https://www.acodei.com/blog/best-stripe-accounting-integrations), so switching ledgers is no escape.

**3. Distribution.** The founder of [Reconcra](https://www.indiehackers.com/product/reconcra), a Shopify and Stripe payout reconciler, reportedly gave up hope because promoting it without money was too hard. I only saw a search summary; the page was blocked.

**4. Base rate.** From memory, not checked: most small solo software products never reach US$1,000 a month. A late entrant in a crowded integration category has no reason to expect better.

**5. Moat and leverage.** Matching logic is easy to copy, and Xero can absorb it. One more week of code probably wins no customers. One accounting firm might bring several.

**What you own:** months of work, and presumably knowledge of the edge cases. I know of no audience, bookkeeper contacts or users. Those would matter more than the code. The months already spent are no reason to spend more.

**Time cost:** I don't know your main work. Every support ticket about someone's books will compete with it, especially at month end.

## Envelope

All of these are guesses unless noted.

| Input | Figure |
|---|---|
| Price | US$29 a month |
| Target | US$3,000 a month, or about 104 customers |
| Cold contact to paying | 2%, so about 5,200 contacts |
| Monthly churn | 4%, so about 4 new customers a month just to stand still |
| Running cost | US$50–200 a month, before your time and any Xero developer fees (check these) |
| Time to first paying customer | 1–3 months |

Selling through bookkeepers is the only route here that looks workable to me.

## Dead in a year, most likely because
1. Most prospects found Xero's built-in matching good enough.
2. Those with harder cases already used Synder or similar, or a spreadsheet they trusted.
3. You kept handling more edge cases instead of selling, and never found a channel.

## Cheapest test
- **30 November to 4 December:** contact 20 bookkeepers or businesses that use Stripe and Xero. Ask them to show you the last payout they had to fix by hand, how long it took and what they've tried.
- **Offer:** you'll reconcile last month for them, using your tool or by hand, as the start of a US$29-a-month subscription.
- **Pass:** by **11 December**, at least 3 have paid, and they share the same failure case.
- **Fail:** drop it that day. Compliments, waitlist signups and "I'd use that" count as zero.
- **No new features** during the test.

December is a busy, distracted time in New Zealand. Decide now that this won't be your reason to extend the date.

## Questions that would change the verdict
- Does anyone pay for it now, or use it every month? Real retained users would change my answer most.
- What does it handle that Xero and Synder don't? Name one specific case.
- Did you build it for a problem you or a client actually had? How many hours a month did it cost?
- Do you have a route to accounting firms?
- Is it for Xero, or something less well served?
