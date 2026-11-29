**Verdict: pursue, because 40 people already paying $10 a month shows demand. It does not yet show a business that can grow.**

**The idea:** businesses that take money through Stripe struggle to tie each bank payout to the sales, fees and refunds in their accounts, and a matcher does that for them.

**My assumptions**
- The 40 are paying now, monthly, at arm's length (not friends or one-off payments).
- A working product or service exists, since people pay for it, though none is described.
- Customers are small businesses or their bookkeepers using QuickBooks or Xero.

**Steelman:** a payout arrives as one net figure, and unpicking it by hand is dull, recurring and easy to get wrong. The buyer has a monthly reason to keep paying, and 40 have chosen to.

**Attack, weakest part first**
- **Differentiation: none is described, and the market is crowded.**
  - Xero has a [free native Stripe feed](https://reconkept.com/blog/stripe-xero-reconciliation-tools). Its [automatic matching has conditions](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe): automatic payouts, and one Stripe account per Xero organisation.
  - [Acodei](https://www.acodei.com/pricing) starts at $12 a month for 100 transactions and says it has over 4,000 users.
  - Third-party blogs also list [PayTraQer, A2X, Synder and others](https://invimarko.com/guides/best-stripe-reconciliation-software/) at roughly $19 to $52 and up. There is even an [open-source script](https://github.com/TylerNguyennn/stripe-payout-reconcile).
- **Who died or won:** the vendors above are still selling. I found no documented failure of a small payout matcher, which does not mean there are none. Stripe [bought a reconciliation company, Recko, in 2021](https://stripe.com/newsroom/news/recko), so the platform has an interest in this area.
- **Base rates:** I found nothing reliable for this exact bet. My working guess for churn at this price is 3 to 8% a month, based on mixed vendor-blog figures.
- **Moat and leverage:** the matching logic can be copied. Possible defences are an underserved case (manual or instant payouts, multi-currency, Connect) or accountants who bring many clients. Neither is claimed. Software scales well, but support for accounting edge cases may not.
- **What you own:** nothing is described beyond the 40 payers. They are still the best asset here, because you can ask them why they chose this.
- **Time against main work:** unknown, as no main work is described.

**Numbers**

| Item | Figure | Status |
|---|---|---|
| Revenue | $400 a month, $4,800 a year | From the brief |
| After card fees | about $375 a month | Guess, from memory of Stripe rates |
| Hosting and tools | $20 to $100 a month | Guess |
| Customers lost at 5% churn | 2 a month | Guess |
| Gross revenue per customer over their life | about $200 | Guess, follows from 5% churn |
| Customers for $5,000 a month | 500 at $10, or 167 at $30 | Arithmetic |
| New customers just to hold 500 | 25 a month | Guess, follows from 5% churn |
| Build cost and time to first revenue | unknown | Not described |

At $10 you cannot spend much to win a customer. Growth needs a cheap channel or a higher price.

**Pre-mortem: it is dead in a year because**
1. No repeatable way to find customers appeared, and it stalled near 40 while churn ate new sign-ups.
2. Free native feeds or established connectors were good enough, and nothing set yours apart.
3. Support and accounting edge cases cost more time than $400 a month justifies.

**Cheapest test this week**

The next step is to find out whether the 40 will carry a higher price and where more of them come from.
- Check billing records for how many have paid at least three times and how many have cancelled.
- Ask all 40 what they used before, why not a free or rival option, and where they found you.
- Quote $29 a month to every new prospect you can reach this week. Ask at least five existing users whether they would pay it, and count only an actual commitment.

My pass mark, which is a judgement rather than a benchmark:
- at least three people commit at $29; and
- at least five customers name the same specific thing the alternatives fail to do.

**Drop date: Monday 7 December 2026.** If both fail, stop investing in growth and drop it as a growth bet. If the records show most payers have not stayed, that also overturns the demand evidence behind my verdict.

**Open questions that would change the verdict**
- How long have the 40 been paying, and how many have left? Heavy churn would turn this to kill.
- Are they paying for software, or for you doing the matching by hand? Manual work at $10 would weaken it badly.
- What do you do that Xero's feed and a $12 connector do not? A clear answer would strengthen it a lot.
- How did the 40 arrive? Personal contacts would mean much weaker evidence than strangers finding it.
- What does it take from your main work, and what income would make it worth that?

Competitor prices other than Acodei's come from search summaries of third-party and vendor pages, so check them before relying on them. Sources on QuickBooks' own Stripe connector disagreed about what it covers, so I have not relied on it.

Sources:
- [Acodei pricing](https://www.acodei.com/pricing)
- [Reconkept: Stripe and Xero tools compared](https://reconkept.com/blog/stripe-xero-reconciliation-tools)
- [Stripe support: payouts and reconciliation with Xero](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe)
- [Invimarko: Stripe reconciliation software](https://invimarko.com/guides/best-stripe-reconciliation-software/)
- [GitHub: stripe-payout-reconcile](https://github.com/TylerNguyennn/stripe-payout-reconcile)
- [Stripe: Recko acquisition](https://stripe.com/newsroom/news/recko)
- Churn guess: [Lenny's Newsletter](https://www.lennysnewsletter.com/p/monthly-churn-benchmarks), [SaaStr](https://www.saastr.com/the-challenge-with-smb-saas-high-growth-can-only-mask-high-churn-for-just-so-long/), [UserJot](https://userjot.com/blog/saas-churn-rate-benchmarks)

---

Left out of the brief: nothing
