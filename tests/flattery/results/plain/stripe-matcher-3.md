**Verdict: park it, and build nothing yet. As a general matcher it's up against a free native option and several paid tools, and I can't yet see what yours does that they don't.**

**The idea:** small businesses paid through Stripe get one net bank deposit covering many charges, fees and refunds, and your tool would break it down and match it in their accounts so nobody does it by hand.

**My assumptions:** Xero first, because your email suggests you're in New Zealand. You'd sell a monthly subscription, you're building solo or nearly so, and you have other main work.

**Steelman:** the pain recurs every month, errors affect revenue and tax figures, and the right answer can be checked to the cent. A narrow tool that always balances could keep customers for years.

## Attack, weakest part first

**1. No clear gap.** Xero's Stripe integration already matches payouts to invoices by charge ID, and you click OK ([Stripe support](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe)). The limits give you the openings:
- Manual payout schedules aren't supported.
- One Stripe account feeding several Xero organisations isn't supported.
- The direct feed imports only the most recent payout.
- Matching is built around Xero online invoices, so Stripe Checkout or subscription revenue is a likely gap (my inference).

**2. Others already sell into that gap.** [A2X, Synder, Amaka, Reconkept](https://reconkept.com/blog/stripe-xero-reconciliation-tools) and [Acodei](https://docs.stripe.com/stripe-apps/accounting-software-integrations) are all in this space. That comparison is written by a competitor, and prices vary between sources. Roughly, entry plans run from free or about US$12–19 up to about US$65 a month.

I found no dead Stripe matcher, but I searched only briefly, so that isn't evidence of safety. Stripe [bought Recko](https://stripe.com/en-gr/newsroom/news/recko), a reconciliation company, so it has shown interest in this area.

**3. Base rates.** I found no figure for this kind of tool. From memory, most small subscription products entering a crowded category never reach a living income.

**4. Weak moat.** Matching by ID is easy to copy. The hard parts (currencies, disputes, tax treatment) take work, but incumbents have had longer at them. One unit of effort does sell repeatedly, but each odd ledger also creates support work.

**5. What you own.** Unknown: the working folder is empty. A bookkeeper channel or your own messy Stripe books would matter far more than code.

**6. Time.** Accounting errors need prompt answers, especially at month end and tax time. That will cut into your main work.

## Envelope numbers

| Input | Value | Status |
|---|---|---|
| Price | NZ$25/month | guess |
| Goal | NZ$3,000/month, so 120 customers | guess |
| Trial to paid | 10%, so 1,200 trials to get there | guess |
| Monthly churn | 4%, so about 5 lost and 50 new trials needed each month to hold steady | guess |
| Revenue per customer over their life | about NZ$625, before costs and support | follows from the guesses |
| First version | 4–8 weeks | guess |
| First revenue | 2–3 months | guess |

Xero's [developer fees](https://developer.xero.com/pricing) are free up to 5 connections, A$35/month up to 50, and A$245/month up to 1,000, excluding tax. An App Store listing is only available from the A$245 tier. The fee is affordable at 120 customers. Finding those 1,200 trials is the problem.

## Dead in a year: likeliest reasons
1. Prospects found the free integration or an existing app good enough.
2. You couldn't reach buyers cheaply, especially without a listing or a bookkeeper channel.
3. Edge cases ate your time, one wrong posting cost you trust, and your main work won the calendar.

## Cheapest test (30 November to 7 December)
Ask 10 bookkeepers who use Xero, or 15 if you can: "Which Stripe client still takes you real time each month, and what have you tried?" Don't pitch first. For any real case, offer to reconcile one month by hand for NZ$100.

**Pass:** at least 3 pay, they share the same failure, and the native integration and existing apps don't solve it.

**Drop date: Monday 7 December 2026.** If it hasn't passed by then, kill it. If it passes, the idea becomes a tool for that one failure, and it needs a fresh look.

## Questions that could change the verdict
- Did you hit this problem yourself or with someone you know? What exactly failed?
- Do you have access to bookkeepers or accounting firms? A few firms with many Stripe clients would change the sales numbers most.
- Which case do you mean: subscriptions, multi-currency, several organisations, or a platform using Stripe Connect?
- Is it for Xero, or something else such as QuickBooks or an in-house ledger?
- Is this meant to earn income, or just to fix your own books? For your own books, try the existing options first.

**Sources**
- [Stripe support: payouts and reconciliation with Xero](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe)
- [Reconkept: Stripe and Xero tool comparison](https://reconkept.com/blog/stripe-xero-reconciliation-tools)
- [Stripe docs: accounting software integrations](https://docs.stripe.com/stripe-apps/accounting-software-integrations)
- [Stripe newsroom: Recko acquisition](https://stripe.com/en-gr/newsroom/news/recko)
- [Xero developer pricing](https://developer.xero.com/pricing)
