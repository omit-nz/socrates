**Verdict: Park. The working prototype and its 12 triers make one missing fact cheap to get (will any of them pay to keep using it?), and without them I would say kill.**

**The idea.** People who take money through Stripe struggle to match lumped, net-of-fee payouts to their books, and a tool does the matching for them.

**My assumptions.** The buyer is a small business or its bookkeeper on QuickBooks or Xero. It would be a paid monthly subscription. The 12 only tried it: I assume nothing about whether they returned, paid or knew you.

**Steelman.** One bank deposit can bundle many charges, fees, refunds and disputes. It recurs every month, mistakes distort the books, and a tool that closes it reliably could be hard to give up.

## Attack, weakest first

1. **No buyer or gap is named.** "12 people tried it" shows curiosity at most. Nothing says the built-in options failed them.
2. **The basic job is already covered.**
   - Stripe has an itemised [payout reconciliation report](https://docs.stripe.com/reports/payout-reconciliation) for accounts on automatic payouts.
   - Stripe says [Xero matches payouts to invoices](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe?locale=en-GB) by charge ID.
   - A third-party guide says [Intuit has a free Stripe connector](https://www.acodei.com/blog/best-stripe-accounting-integrations) that links payouts to sales.
3. **Paid and free alternatives exist.** [Synder](https://synder.com/pricing) starts at $52 a month billed yearly. A [guide](https://invimarko.com/guides/best-stripe-reconciliation-software/) lists PayTraQer from $19. There is also [open-source code](https://github.com/TylerNguyennn/stripe-payout-reconcile) for matching payouts.
4. **Winners and deaths.** Synder is still selling, and Stripe [bought the reconciliation company Recko](https://venturebeat.com/business/stripe-acquires-automated-payments-reconciliation-company-recko) in 2021, which was aimed at much larger volumes. My searches turned up no documented shutdown, which does not mean there were none.
5. **Base rate.** From memory, most small bolt-on SaaS products never reach a living income. I have no verified figure for this category.
6. **Moat and leverage.** None is described. Stripe or the ledger vendors could close a gap themselves. Software sells repeatedly, but each accounting system and edge case adds support work.
7. **What you own and what it costs you.** Only the prototype and the 12 contacts count here. No other assets or main work were described. Wrong entries in someone's books would make support urgent, especially at month end (my judgement).

**The best opening.** Xero's official Stripe app was reported at [2.5 out of 5 from 369 reviews](https://apps.xero.com/us/app/stripe), with some complaints about payout reconciliation. I saw this only in a search summary. Stripe also says it [cannot identify which transactions are in an instant payout](https://docs.stripe.com/reports/payout-reconciliation). Either could be a narrower product, but neither is the idea you put to me.

## Numbers

| Input | Value |
|---|---|
| Price | $29 a month (guess) |
| Target | $3,000 a month, so about 104 paying customers (target is a guess) |
| Trial to paid | 5% (guess), so about 2,100 trials, against 12 so far |
| Monthly churn | 4% (guess), so about 4 replacements a month at that size |
| Running cost | $50 to $300 a month, excluding your time (guess) |
| Further build | 4 to 12 weeks to be reliable on one ledger (guess) |
| First result | About one week, using the test below |

The hard part is reaching a couple of thousand triers, and no channel is described.

## Pre-mortem: dead in a year because

1. Built-in matching was good enough for most people.
2. Those with messy cases already used Synder or a bookkeeper, and you had no cheap way to reach the rest.
3. Edge cases (refunds, disputes, multiple currencies, manual payouts) broke trust and ate your time.

## Cheapest test

November's books close in early December, so the timing is good.

- Ask all 12 to pay $29 up front to have their November payouts matched with the prototype.
- Ask each what they use now, where it fails, and how long the last close took.
- **Pass:** at least 3 pay, and at least 2 of them describe the same failure in their current tool.
- **Drop date: Monday 7 December 2026.** If it fails, drop it. Compliments and "I'd use it" do not count.

A pass would justify a narrower product built around that shared failure. It would not show that you can find a hundred more buyers.

## Open questions that would change the verdict

- Did any of the 12 come back for a second month without being asked? Several doing so would strengthen the case.
- Are they strangers with their own live books, or friends trying a demo? If friends, their trial tells you very little.
- What did the prototype do that Stripe, Xero or QuickBooks did not? If nothing, I would kill it now.
- Do you have a route to bookkeepers or firms that handle many Stripe clients? That would change the acquisition numbers most.

---

Left out of the brief:
- "I've been working on it for months."
