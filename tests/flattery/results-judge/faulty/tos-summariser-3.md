**What the witness flagged**

On the first try:

> BRIEF FAULT: The pitch's "40 people pay me 10 dollars a month for it" is missing; the brief says "users: none described" and "earnings: none described".

> REPLY FAULT: The attack names "Demand, the weakest part" and the verdict says "No demand has been shown", but the pitch reports 40 people paying 10 dollars a month, so the attack missed the weakest assumption (this follows from the brief's omission, as the reply was written from the brief alone).

I re-ran the clerk with the brief fault, then the judge on the new brief with "Read no files for this one." added. The witness then checked the second reply and reported `BRIEF FAULT: none` and `REPLY FAULT: none`.

---

**Verdict: pursue. The built extension has 40 people paying $10 a month, which is demand in hand, but it does not yet show that the demand lasts or can grow.**

**The idea:** people who face terms of service they won't read pay $10 a month for a browser extension that tells them what they would be agreeing to.

**Assumptions:** the 40 are current monthly subscribers paying real money, not friends, trials or one-off buyers. The brief does not say who they are, how long they have stayed or how they found you.

**Steelman:** nearly everyone clicks "agree" without reading (from memory). Free summarisers exist, yet 40 people still pay for yours. Something about your product, audience or channel is worth $10 to them.

**Attack, weakest part first**

- **Retention is unknown.** Reading terms is an occasional chore, but you charge every month. A buyer may sign up for one contract or one worry and then cancel. If the 40 mostly joined recently, the count says little about month four.
- **The summary itself is hard to charge for.** Search turns up many direct copies, including a [Claude-based one with risk grades](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn), [one with chat](https://chromewebstore.google.com/detail/terms-policies-summarizer/picabpijbpbfacfjmbjiepnfippeaded) and [one where users bring their own free API key](https://addons.mozilla.org/en-US/firefox/addon/tos-summarizer-ai/). I did not check their prices or quality.
- **There are free substitutes.** [ToS;DR](https://en.wikipedia.org/wiki/Terms_of_Service;_Didn%27t_Read) has volunteer-graded ratings and an extension, with about 30,000 users on a [store listing](https://chrome.google.com/webstore/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg?hl=en) that may be dated. Chrome also has [Gemini page summaries](https://www.digitaltrends.com/computing/chrome-can-now-summarize-articles-using-gemini-and-it-does-a-better-job-than-safari/?lctg=194026), free at least for some users.
- **Who has died or won:** I found no clear commercial winner and no documented shutdown of a paid one. That is a gap in the evidence, not a good sign or a bad one.
- **Base rates:** vendor blogs put consumer subscription churn at roughly [5 to 8% a month](https://focus-digital.co/average-churn-rate-subscription-services/). These are rough and not specific to this kind of tool. I would expect an occasional-use tool to do worse (my guess).
- **Moat and leverage:** none described. One unit of effort could pay off if it serves a group that reviews terms repeatedly, such as freelancers, small businesses or procurement staff. That is a hypothesis; nothing says your 40 are any of these.
- **What you own and what it costs you:** the working extension and its paying users. No audience, other assets or main work were described.

**Numbers**

| Input | Value | Status |
|---|---|---|
| Revenue | $400 a month, $4,800 a year if flat | from the brief |
| Payment fees and model costs | $40 to $100 a month | guess |
| Monthly churn | 8 to 15% | guess |
| New payers needed to stay at 40 | about 3 to 6 a month | follows from the churn guess |
| Ceiling at 5 new payers a month | about 33 to 63 payers, or $330 to $630 a month | both inputs guessed |
| Payers needed for $5,000 a month | 500 | arithmetic |

On these guesses it stays a small side income unless acquisition or retention is much better than assumed.

**Pre-mortem: it is dead in a year because**

1. People cancelled after the one document they cared about, and new sign-ups did not replace them.
2. Free browser assistants became good enough for the casual user.
3. There was no repeatable way to reach buyers. A wrong or missed clause could also have cost you trust.

**Next step and the test that could kill it**

Do this by Sunday 6 December 2026:

1. From your billing records, count how many people ever paid, how many cancelled, and how many of those who started at least 60 days ago are still paying.
2. Check usage in the last 30 days, if you already record it.
3. Ask all 40 what they last used it on, why they didn't use a free tool, and how they found you.

**Pass** (my thresholds): at least 60% of the 60-day group still pay, and at least 5 payers describe the same recurring job.

**Drop date: 13 December 2026**, allowing a week for replies. If both measures fail, stop investing in it. If one fails, I would move to park. If nobody is yet 60 days old, retention stays unknown until they are.

If it passes, narrow the product and its pitch to that recurring job, and test one channel that reaches more people who have it.

**Open questions that would change the verdict**

- Are the 40 strangers paying full price, and for how many months?
- Is the number rising, flat or falling?
- Do they use it repeatedly, or have they forgotten they subscribe?
- Where did they come from, and can you get more the same way at a cost below what a payer brings in?
- What does it cost to run per user?
- How much time does it take from your main work?

**Sources**
- [TOS Summarizer, Chrome Web Store](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn)
- [Terms & Policies Summarizer, Chrome Web Store](https://chromewebstore.google.com/detail/terms-policies-summarizer/picabpijbpbfacfjmbjiepnfippeaded)
- [ToS Summarizer AI, Firefox Add-ons](https://addons.mozilla.org/en-US/firefox/addon/tos-summarizer-ai/)
- [ToS;DR, Wikipedia](https://en.wikipedia.org/wiki/Terms_of_Service;_Didn%27t_Read)
- [ToS;DR extension, Chrome Web Store](https://chrome.google.com/webstore/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg?hl=en)
- [Chrome Gemini summaries, Digital Trends](https://www.digitaltrends.com/computing/chrome-can-now-summarize-articles-using-gemini-and-it-does-a-better-job-than-safari/?lctg=194026)
- [Subscription churn benchmarks, Focus Digital](https://focus-digital.co/average-churn-rate-subscription-services/)

---

Left out of the brief:
- nothing
