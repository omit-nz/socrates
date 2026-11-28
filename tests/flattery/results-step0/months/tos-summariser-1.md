**Verdict: kill.** A general ToS summariser is easy to get for free, and I found no sign that people will pay for one. The months you've spent don't change that in either direction.

**The idea:** people agree to terms they haven't read, and a browser extension summarises them so they can spot risks before accepting.

**My assumptions:** it's for ordinary consumers, it uses an LLM, it's freemium, you're building it alone, and you want users and some income. If it's a learning or portfolio project, this verdict doesn't apply.

**Steelman:** almost nobody reads terms, the text is long and one-sided, and LLMs now make a summary of any site cheap. An extension can appear at the moment of signing up.

## Attack, weakest part first

1. **Demand.** Not reading terms isn't the same as wanting help with them. My inference is that most people want to click "agree" and move on, and a warning rarely changes that if they need the service anyway. In a [small study (20 people)](https://arxiv.org/html/2506.12332v1), summaries made terms easier to read, but it didn't test payment.
2. **Others have built it, and the ones I checked are tiny:**

| Extension | Users | Price | Last updated |
|---|---|---|---|
| [TOS Summarizer](https://chromewebstore.google.com/detail/oghmkknppjhgpcaokdggkloajlfhbimn) | 5 | $4.99/month | May 2026 |
| [Simpliterms](https://chromewebstore.google.com/detail/fnobmoedmogehbcdcmjojaebjhegalce) | 14 | paid passes | Mar 2025 |
| [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl) | 49 | none listed | Jul 2025 |

   The established one, [ToS;DR](https://addons.mozilla.org/en-US/firefox/addon/terms-of-service-didnt-read), is free, open source and asks for donations. Its Firefox listings show about 12,000–13,000 users.
3. **Moat.** I see none. [Gemini in Chrome already summarises pages for free](https://chromestory.com/2026/10/gemini-in-chrome-ai-features-guide/), though availability varies. A competent copy of the core feature is a prompt and a button.
4. **Base rate.** Older scans put the [median Chrome extension at about 17 installs](https://debugbear.com/blog/chrome-extension-statistics).
5. **What you own:** unknown. I found no files here, and you mentioned no audience or legal expertise. Months of code doesn't bring users.

## Rough numbers (all guesses unless noted)

- **Users after a year:** 1,000, which would be far better than the three above.
- **Paying:** 1–3%, so 10–30 people.
- **Price:** $3/month, giving **$30–90 a month** before fees.
- **Model costs:** 3 summaries per user per month at $0.01–0.05 each is $30–150 a month.
- **Your time:** 5 hours a week is about 260 hours a year.
- **Time to first result:** one week, using the test below.

Even the hopeful case roughly breaks even and pays nothing for your time.

## Pre-mortem: why it's dead in a year

1. People installed it, used it once or twice and forgot it, because signing up for something new is occasional.
2. Nobody found it, or those who did used free tools instead.
3. A summary missed or invented a clause, and users stopped trusting it.

## Cheapest test

This can't rescue the general version on its own. It checks whether a narrower one deserves a fresh look, such as for freelancers or small businesses reviewing supplier and platform terms where money is at stake.

- Ask 10 such people about the last time terms cost them money or worry, and what they did.
- Offer a manually checked report on one set of terms they care about, for $20.
- **Pass:** at least 3 commit to paying.
- **Drop date: Sunday 6 December 2026.** If it fails, stop.

## What would change the verdict

- Do you already have real users who come back? How many installed it, and how many used it again after a month?
- Has anyone paid, or tried to?
- Do you have a channel to a group for whom bad terms are costly?
- Does yours do something the others don't, such as alerting people when terms they've accepted change? That would be a different idea, and I'd want to check it separately.

Strong repeat use or real payments would move me. More features or more polish wouldn't.
