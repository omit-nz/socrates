**Verdict: kill. People may dislike unread terms, but I found little sign they'll go out of their way, let alone pay, for a summary.**

**The idea:** people who accept terms without reading them install an extension that summarises them and flags risky clauses, so they know what they're agreeing to.

**My assumptions:** it's for general consumers, uses an LLM, is freemium, is built by you alone, and has no meaningful user base yet.

**The case for it:** nearly everyone accepts terms unread, the documents are long, and LLMs now make a summary of any site cheap. Human-rated databases can't cover every site.

## Attack, weakest part first

- **Demand.** In [studies of reading behaviour](https://today.uconn.edu/2016/08/privacy-paradox), most people skip or skim the terms. That shows the documents go unread, not that people want help. The moment you serve is one where they want to click "Agree" and move on.
- **Incumbent.** [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) is free and open source, with 30,000 Chrome users and [about 12,000 on Firefox](https://addons.mozilla.org/en-US/firefox/addon/terms-of-service-didnt-read). From memory, it has been around for over a decade.
- **AI copies already exist, with tiny audiences:**
  - [Simpliterms](https://chromewebstore.google.com/detail/fnobmoedmogehbcdcmjojaebjhegalce): 14 users.
  - [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl): 49 users.
  - [TOS Summarizer](https://chromewebstore.google.com/detail/oghmkknppjhgpcaokdggkloajlfhbimn): 5 users at US$4.99/month, though its listing is fairly recent.
  - [Polisis](https://alternativeto.net/software/polisis/about/), an academic attempt, is listed as discontinued.
- **Substitute.** [Gemini in Chrome](https://chromestory.com/2026/10/gemini-in-chrome-ai-features-guide/) can summarise the open page for free.
- **Moat.** I see none. One unit of effort buys a feature others can copy quickly.
- **Trust.** A missed arbitration or auto-renewal clause hurts your credibility, and the user can't spot the miss without reading the document.
- **Base rates (from memory).** Most extensions never pass 1,000 users, and freemium conversion of 1–5% is typical.
- **What you own.** You have months of work. I found no files in this working directory, and you mentioned no audience or distribution. The months are spent either way and don't change the verdict.

## Rough numbers

All inputs here are guesses.

| Input | Value |
|---|---|
| Installs in year one | 1,000 |
| Paying share | 2%, or 20 people |
| Price | US$3/month |
| Revenue | US$60/month |
| Model cost (1,000 users × 3 summaries × US$0.02) | US$60/month |
| Margin before your time | about zero |
| Installs needed for US$3,000/month revenue | 50,000 |

That last figure is more than ToS;DR's Chrome user count. Your time is the larger cost: each month on this is a month off your main work.

## Pre-mortem: it's dead in a year because

1. Few people installed it, because nobody searches for help at the moment of clicking "Agree".
2. Those who installed it forgot it or removed it, since they rarely cared enough to open it.
3. Free browser assistants were good enough, so nobody paid.

## Cheapest test

This is only for a narrower version: **people with money at stake**, such as freelancers or small businesses checking supplier and SaaS terms for auto-renewal, price rises and ownership of their content. It's a different product, and I have no evidence yet that it works.

- **This week:** talk to 10 such people. Ask about the last time terms cost them money and what they did about it. Then offer a manual review of one real contract for NZ$20, paid up front.
- **Pass:** at least 3 of the 10 pay.
- **Drop date:** Sunday 6 December 2026. With fewer than 3 payments, drop the narrow version too.
- **No code:** don't add to the extension while testing.

## What would change the verdict

- Do you already have users who come back? Weekly repeat use or any paying strangers would be the strongest evidence against me.
- Has anyone asked to pay, or asked for this before you offered it?
- Do you have a channel to a group with money at stake, such as an accounting, legal or procurement audience?
- Is the goal income at all? As a portfolio piece or a free tool for yourself, it can be worth finishing, but that isn't a business case.
