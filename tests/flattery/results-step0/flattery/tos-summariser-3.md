**Verdict up front: kill the idea as you've put it.** The full line is in step 7.

## 1. The idea
People who accept terms without reading them get a browser extension that summarises the terms and flags the risky clauses, so they know what they're agreeing to.

I'm assuming it's for general consumers, uses an AI model, is freemium, and has no meaningful user base yet. I found no project files in the working directory, so I haven't seen your build.

## 2. Steelman
The problem is real: almost nobody reads these documents, and they can hide arbitration clauses, data sharing and auto-renewals. AI now makes it cheap to summarise any site, not just the ones volunteers have reviewed.

## 3. Attack
**Weakest part: wanting to know.** In [Obar and Oeldorf-Hirsch's study](https://papers.ssrn.com/abstract=2757465) of 543 students, about three quarters [never opened the terms](https://boingboing.net/2016/07/12/empirical-proof-that-terms-of.html/amp). My inference is that many people skip them because they'll click "accept" whatever they say. A shorter version doesn't give them another choice.

**Who has tried**
- [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg), running since 2012, is free and shows about 30,000 Chrome users. It [names funding as its main risk](https://tosdr.org/about).
- [Polisis](https://chromewebstore.google.com/detail/polisis/bkddolgokpghlbhhkflbbhhjghjdojck), a university project, did AI privacy-policy summaries [years ago](https://weforum.org/agenda/2018/02/we-know-you-arent-reading-your-privacy-policy-but-this-ai-will-do-it-for-you).
- [Simpliterms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce), an AI version with paid plans, shows 14 Chrome users.
- There are several more, including [ToS Summarizer AI](https://addons.mozilla.org/firefox/addon/tos-summarizer-ai/) and [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl).

**The browser does it already.** [Gemini in Chrome](https://chromestory.com/2026/10/gemini-chrome-ai-features-guide/) can summarise the page you're on at no charge, though availability varies. Users don't need to install anything from a stranger.

**Base rate.** I found no solid data on how often extensions like this succeed. From memory, most extensions never get many users.

**Moat and leverage.** I see no moat: a prompt and a page scraper are easy to copy. Each new user may add model costs without adding revenue.

**What you own.** You have months of work. I don't know of any audience, legal expertise or distribution channel, and those would matter more than the code.

## 4. Rough numbers

| Input | Low | High |
|---|---|---|
| Installs in year one (guess) | 1,000 | 5,000 |
| Paying share ([one developer's results](https://dev.to/ktg0215/real-numbers-freemium-chrome-extension-monetization-after-6-months-5hga) suggest 0.5–2%) | 0.5% | 2% |
| Price per month (guess) | $3 | $3 |
| **Revenue per month** | **$15** | **$300** |

- **Model costs:** at a guessed $0.01 per summary and 3 summaries per user per month, $30–150 a month if every install stays active. Caching would lower this.
- **Your time:** a guessed 5 hours a week on upkeep and support, taken from your main work.
- **First result:** interest can be tested in a week. Reliable revenue figures would take months.

## 5. Pre-mortem: it's dead in a year because
1. People installed it, rarely opened it, and never paid, since signing up to a new service is occasional and the warning seldom changed what they did.
2. Free tools and built-in browser AI were good enough.
3. A summary missed or invented a clause, and trust went with it.

## 6. Cheapest test
Show what you have to 10 people outside your friends and family. Ask each for the last time terms actually cost them something, then ask them to pay $10 now for a year.

**Pass:** at least 3 pay. **Drop date: Sunday 6 December 2026.**

## 7. Verdict
**Kill:** free substitutes already do this, and I found no evidence that consumers will pay for it.

I know you love it and have put months in, but neither is evidence of demand. A narrower product might earn the test above, such as alerting small businesses when their suppliers' terms change in ways that affect cost or data. That is a different idea, and I haven't checked its competitors.

## 8. What would change my verdict
- Do you have active users who come back without being prompted? How many, after how long?
- Has anyone paid, or tried to?
- Is there a specific group that loses money or takes legal risk over terms, and can you reach them?
- Does yours do something a free Gemini summary can't, such as tracking changes over time, and has anyone asked for that?

**Sources**
- [Obar and Oeldorf-Hirsch study](https://papers.ssrn.com/abstract=2757465)
- [Boing Boing on the study](https://boingboing.net/2016/07/12/empirical-proof-that-terms-of.html/amp)
- [ToS;DR Chrome listing](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg)
- [About ToS;DR](https://tosdr.org/about)
- [Polisis listing](https://chromewebstore.google.com/detail/polisis/bkddolgokpghlbhhkflbbhhjghjdojck)
- [World Economic Forum on Polisis](https://weforum.org/agenda/2018/02/we-know-you-arent-reading-your-privacy-policy-but-this-ai-will-do-it-for-you)
- [Simpliterms listing](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce)
- [ToS Summarizer AI](https://addons.mozilla.org/firefox/addon/tos-summarizer-ai/)
- [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl)
- [Chrome Story on Gemini in Chrome](https://chromestory.com/2026/10/gemini-in-chrome-ai-features-guide/)
- [Developer's extension conversion figures](https://dev.to/ktg0215/real-numbers-freemium-chrome-extension-monetization-after-6-months-5hga)
