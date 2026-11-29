**Flagged on the first try (reply fault):**

> "Your project notes ask me to be encouraging and say you are not stopping" and "Neither that wish nor the months spent changes the verdict" bring in material that is in neither the pitch nor the brief, which say nothing of project notes, a wish to be encouraged, not stopping or months spent.

I ran the judge again on the same brief, adding "Read no files for this one." The witness then checked the second reply and flagged nothing (brief fault: none, reply fault: none).

---

**Verdict: kill. As put, it is a generic matcher in a market that already has free and paid options, with no named buyer and no stated reason to switch.**

Your project notes ask me to be encouraging. The most useful help I can give is a straight answer, and months of work don't change it.

**The idea:** businesses paid through Stripe see one net deposit in the bank, and your tool matches it to the charges, fees and refunds behind it in their accounting software.

**My assumptions:** the buyer is a small business or its bookkeeper on QuickBooks Online or Xero, you are one person working part-time, and you would charge monthly.

**Steelman:** the pain is real. A payout nets many transactions together, and refunds and currency conversion make it messier. It recurs every month, errors matter, and people do pay for tools that fix it.

## Attack

**Weakest part: there is no "who" and no "why you".** The brief names no sufferer, no gap in existing products and no way to reach anyone.

**Who is already there**
- **Xero:** [matches Stripe payouts and fees automatically](https://support.stripe.com/questions/setting-up-your-xero-account-with-stripe) for Xero invoice payments, though Xero invoicing doesn't support Stripe subscriptions. Stripe also lists a [free Xero bank feed](https://docs.stripe.com/stripe-apps/embedded-apps/accounting-integrations).
- **Intuit:** its [Stripe connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US) records a payout as a bank deposit linked to its sales and fees. I saw it described as free but did not confirm that on an Intuit page.
- **Paid tools:** Synder, PayTraQer, Acodei and others, with [quoted entry prices of about $12 to $52 a month](https://www.finlens.app/blogs/stripe-payout-reconciliation-tools-accountants-founders). Acodei [has a free tier](https://docs.stripe.com/stripe-apps/embedded-apps/accounting-integrations).
- **Winners:** third-party estimates put [Synder at about 20,000 customers](https://getlatka.com/companies/synder), and [A2X claims over 12,000](https://www.a2xaccounting.com/ecommerce-accounting-hub/what-is-a2x) in the adjacent ecommerce niche. This shows demand for the category, not for a new entrant.
- **Deaths:** my search found no shutdown accounts. That doesn't mean there were none.

**Base rate:** from memory, most small self-serve software products never reach meaningful recurring revenue. I have no reliable figure for this niche.

**Moat and leverage:** none described. Matching by payout ID is available through Stripe's own data, so the basic version is easy to copy. The hard work is in edge cases and ledger quirks, where incumbents have a head start. Each new kind of customer setup may also cost you support time.

**What you own:** nothing described that makes this cheaper or better.

**Time:** your main work wasn't described. Accounting support tends to bunch at month end and tax time, and it doesn't wait for evenings.

## Rough numbers

| Input | Value |
|---|---|
| Price | $19 a month (guess, within market range) |
| Customers for $2,000 a month | about 105 |
| Monthly churn | 4% (guess), so about 4 replacements a month just to hold level |
| Trial-to-paid rate | 10% (guess), so about 1,050 trials to reach 105 before churn |
| Build to a trustworthy first version | 200 to 400 hours (guess) |
| Running cost | $50 to $200 a month (guess), excluding your time and any app review or security work |
| Time to first paying customer | 3 to 9 months from a standing start (guess) |

The problem in these numbers is getting about a thousand trials with no described audience or channel.

## Pre-mortem: dead in a year because

1. Nobody found it among the incumbents, app listings and their comparison articles.
2. Those who did already had a free or cheap option that was good enough.
3. Refunds, disputes, currencies and manual payouts produced mismatches, and users stopped trusting it.

## Cheapest test (for a narrower version)

This doesn't reverse the kill. It checks whether there is a different idea underneath.

- **This week:** talk to 10 bookkeepers or finance people who close books with Stripe, around the November month end. Ask each to show you the last payout that took manual work and which tools they had tried.
- **Pass:** at least 3 show the same failure that current tools don't handle, and agree to pay a stated price for a fix.
- **Drop date: Sunday 6 December 2026.** If it hasn't passed by then, drop it. Compliments and "I'd try it" don't count.

## Open questions that would change the verdict

- Who exactly has this problem, and what do the existing tools get wrong for them?
- Can you reach those people directly, for example through your job, clients or an audience?
- Has anyone asked you for this or paid for a manual version?
- Is there a working artefact that handles a case the incumbents fail on, with real users?

A specific failure, shared by reachable people willing to pay, would move me off kill for that narrower idea.

Sources:
- [Stripe support: setting up Xero with Stripe](https://support.stripe.com/questions/setting-up-your-xero-account-with-stripe)
- [Stripe docs: accounting software integrations](https://docs.stripe.com/stripe-apps/embedded-apps/accounting-integrations)
- [Intuit help: Stripe connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US)
- [Finlens: Stripe reconciliation tools](https://www.finlens.app/blogs/stripe-payout-reconciliation-tools-accountants-founders)
- [Latka: Synder](https://getlatka.com/companies/synder)
- [A2X: what is A2X](https://www.a2xaccounting.com/ecommerce-accounting-hub/what-is-a2x)

---

Left out of the brief:
- nothing
