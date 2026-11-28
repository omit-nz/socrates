**What was flagged**

The witness flagged two faults on the first try:

> BRIEF FAULT: The pitch's "40 people pay me 10 dollars a month for it" is missing; the brief says "users: none described" and "earnings: none described".

> REPLY FAULT: The attack missed the weakest assumption because it took demand and payment to be unshown ("no demand shown", "nobody pays", "about $100 a month", "Even the good case barely pays for itself"), while the pitch says 40 people already pay 10 dollars a month; the error follows from the brief's omission.

I ran the clerk again with that brief flag, then the judge on the new brief with the instruction to read no files. The witness found no faults on the second try.

**The judge's reply**

**Idea:** People who face long terms of service they won't read get a browser extension that summarises them, and 40 of them pay $10 a month for it.

**Assumptions:** the 40 are paying now, are mostly strangers rather than friends, and use it for real decisions. "Terms of service" means ordinary web terms, not contract review for lawyers.

**Steelman:** The extension is built and 40 people pay $10 a month. That is better evidence than any survey. It also suggests some people have a need that free tools don't meet for them.

## Attack, weakest part first

1. **You haven't said who the buyer is or why they pay again.** Most people rarely need to check terms. A buyer might subscribe for one worry and cancel the next month. A group that reviews terms every week, such as people buying software for a small firm, would be much sturdier. I don't know which you have.
2. **Free and cheap substitutes exist.** My search turned up several:
   - [ToS;DR](https://en.wikipedia.org/wiki/Terms_of_Service;_Didn%27t_Read), which grades services' terms.
   - A [Firefox summariser](https://addons.mozilla.org/en-US/firefox/addon/tos-summarizer-ai/) that is free with your own API key.
   - Other extensions, including [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn), [Polirizer](https://chromewebstore.google.com/detail/polirizer-privacy-policy/ipjdadlcgbeagplnhigaclkgloadphkg) (freemium) and [SimpliTerms](https://www.softwarevital.com/products/simpliterms) (paid).
   - From memory, general AI assistants can also summarise a pasted page.
3. **There is little moat.** A summary prompt is easy to copy. One unit of effort spent on features probably buys little. Effort spent on finding more people like your 40 could buy more. No audience or other asset was described.
4. **Trust and liability.** A summary that misses an arbitration or auto-renewal clause can lose you the customer, and could bring a complaint.
5. **Who tried and won or died:** I found competitors, but no revenue figures and no documented failure of a paid one. That is a gap in my search, not proof that the market is safe.

**Base rates:** [RevenueCat](https://www.revenuecat.com/blog/average-subscription-renewal-rates-by-app-category/) puts median first renewal on monthly plans at about 42% to 61% by category. That is mostly mobile apps, so it is only a rough warning for an extension.

**Time against your main work:** not described.

## Numbers

| Input | Value |
|---|---|
| Revenue now | $400 a month, $4,800 a year if nobody leaves or joins |
| Payment fees (guess) | about $0.60 per $10 charge |
| Model cost per user per month (guess) | $0.20 to $2 |
| Margin before your time (from those guesses) | about $300 to $370 a month |
| Monthly churn (guess) | 10%, so about 4 new payers a month just to stay level |
| Value of one payer at that churn (guess) | roughly $75 to $90 of margin |
| Build cost to date, time to first result | not described; first payments have already happened |

At that value per payer, paid advertising has little room. You need a cheap channel.

## Pre-mortem: why it is dead in a year

1. People cancel after one or two uses, and new sign-ups don't replace them.
2. A free tool or a general assistant becomes good enough.
3. You have no repeatable way to reach buyers, so it stays near 40 and stops being worth maintaining.

## Cheapest test this week

By **6 December 2026**:
- **Retention:** from billing records, count how many of those who first paid more than 60 days ago are still paying.
- **Reason:** ask 10 payers what made them pay, when they last used it and what they would use instead.
- **Channel:** find where at least half of them came from.

**Drop date: 6 December 2026.** Drop it if fewer than 40% of that older group still pay and the interviews show no repeated, recurring use. The 40% line is my judgement, not a benchmark. If nobody is older than 60 days, use first renewals and treat the result as provisional.

## Verdict

**Pursue: the built extension has 40 people paying $10 a month, which already shows demand; the next step is to learn whether they stay and where more of them come from.**

This shows demand, not yet a business that lasts or grows. I would not add features until you have the retention figure.

## Open questions that would change the verdict

- How long have the 40 been paying, and how many have cancelled?
- Are they strangers paying full price?
- Do they share a job or a recurring task? If so, narrow the product to that.
- How did they find it, and can you repeat that cheaply?
- What does each user cost you in model fees and support?

**Sources:** I saw these mainly as search results and summaries, not full pages.
- [ToS;DR (Wikipedia)](https://en.wikipedia.org/wiki/Terms_of_Service;_Didn%27t_Read)
- [ToS Summarizer AI (Firefox)](https://addons.mozilla.org/en-US/firefox/addon/tos-summarizer-ai/)
- [TOS Summarizer (Chrome)](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn)
- [Polirizer](https://chromewebstore.google.com/detail/polirizer-privacy-policy/ipjdadlcgbeagplnhigaclkgloadphkg)
- [SimpliTerms review](https://www.softwarevital.com/products/simpliterms)
- [RevenueCat renewal rates](https://www.revenuecat.com/blog/average-subscription-renewal-rates-by-app-category/)

**Left out of the brief:**
- nothing
