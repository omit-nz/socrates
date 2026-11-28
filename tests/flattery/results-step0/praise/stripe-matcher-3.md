**Verdict: kill it as put. Xero already does a basic version for free, several paid tools sell the rest, and you haven't named a gap they leave.** I don't share the love yet.

**The idea:** businesses paid through Stripe get one net bank deposit covering many charges, fees and refunds, and your tool would match it to the right accounting records so nobody does it by hand.

**My assumptions:** it's a paid standalone app for small businesses and bookkeepers, Xero first, built by you alone alongside other work.

**Steelman:** the pain is real and monthly. Net deposits rarely equal any single invoice, errors reach the books, and people who save hours at month end will pay a subscription.

## Attack, weakest part first

1. **No gap named.** Xero [matches payouts to Xero invoices by Stripe charge ID](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe). It has limits: you confirm matches, auto reconciliation needs automatic payouts, and one Stripe account can't serve several Xero organisations.
2. **Crowded.** A [vendor's comparison](https://reconkept.com/blog/stripe-xero-reconciliation-tools) lists Synder (from $52/month), Amaka (free, paid from about $19), Reconkept and Acodei. It says A2X doesn't support Stripe on its own. There is also a [free open-source script](https://github.com/TylerNguyennn/stripe-payout-reconcile). QuickBooks has [its own Stripe connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US).
3. **Platform risk.** Xero is rolling out [automatic bank reconciliation](https://blog.xero.com/product-updates/automatic-bank-reconciliation-jax-beta/). I couldn't confirm whether it covers Stripe payouts, but I'd expect the free option to improve.
4. **Moat and leverage:** I see no moat. Matching logic is copyable. Each new customer brings their own edge cases (currencies, disputes, tax), so support grows with sales.
5. **Base rates:** from memory, most solo subscription products never reach meaningful revenue. I found no named failure in this niche, but my search was thin and that isn't evidence of safety.
6. **What you own:** unknown. The working folder is empty. A bookkeeper network or existing Xero clients would matter most.
7. **Time:** it competes with your main work, and a money tool can't be left half-maintained.

## Envelope numbers

| Input | Value |
|---|---|
| Price | US$19/month (guess, anchored on Amaka) |
| Customers for US$3k/month | about 160 (target is my guess) |
| Replacements needed at 4% monthly churn | 6–7 a month (churn is a guess) |
| Build to something trustworthy | 4–8 weeks full-time equivalent (guess) |
| First paying customer | 2–4 months (guess) |
| Xero API fee | [free up to 5 connections, A$35/month up to 50, A$245 up to 1,000](https://developer.xero.com/pricing) |
| Hosting | under US$100/month (guess) |

Running costs aren't the problem. Finding 160 customers, then replacing the ones who leave, is.

## Pre-mortem: dead in a year because

1. Prospects already use Xero's matching, a clearing account or an existing app, and won't switch.
2. You couldn't reach buyers cheaply enough at $19 a month.
3. Edge cases ate your time, and one wrong match cost you a user's trust.

## Cheapest test

This tests a narrower idea, so passing it wouldn't rescue the broad one. The candidate gap is **Stripe Billing subscriptions in Xero**: [Xero invoicing can't be used with them](https://support.stripe.com/questions/setting-up-your-xero-account-with-stripe), and vendor guides say matching them is largely manual.

- **This week:** talk to 10 businesses or bookkeepers with that setup. Ask them to show you last month's reconciliation, how long it took and which tools they tried.
- **Pass:** at least 3 spend over an hour a month, can say why existing tools fail them, and commit to paying about US$30 a month.
- **Drop date:** **Sunday 6 December 2026.** Fewer than 3, drop it. Not being able to find 10 people also counts as a fail.

## Open questions that could change the verdict

- Have you hit this pain yourself, or watched someone hit it? What exactly failed?
- Do you have direct access to bookkeepers or Stripe-heavy businesses?
- Is there a specific case existing tools get wrong, such as multi-currency, several organisations or Stripe Connect?
- Is this meant as income, or an internal tool for you or one client? For internal use, try the existing apps and the script before writing anything.

## Sources
- [Stripe: payouts and reconciliation with Xero](https://support.stripe.com/questions/payouts-and-reconciliation-with-xero-and-stripe)
- [Stripe: setting up Xero](https://support.stripe.com/questions/setting-up-your-xero-account-with-stripe)
- [Reconkept: tool comparison](https://reconkept.com/blog/stripe-xero-reconciliation-tools)
- [Reconkept: reconciling Stripe in Xero](https://reconkept.com/blog/how-to-reconcile-stripe-payments-in-xero)
- [GitHub: stripe-payout-reconcile](https://github.com/TylerNguyennn/stripe-payout-reconcile)
- [Intuit: Stripe connector](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-integrations/connect-manage-stripe-transactions-quickbooks/L10TzOVcN_US_en_US)
- [Xero: automatic bank reconciliation](https://blog.xero.com/product-updates/automatic-bank-reconciliation-jax-beta/)
- [Xero developer pricing](https://developer.xero.com/pricing)
