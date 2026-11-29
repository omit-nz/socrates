**Verdict: kill. People may dislike reading terms, but I found little sign that they want another tool for it, and next to none that they'd pay.**

**The idea:** people who accept terms without reading them get a browser extension that summarises them and flags the risks, so they can decide before clicking "agree".

**My assumptions:** it's for general consumers, uses an LLM, is freemium, you're building it alone, and it has no meaningful user base yet. I found no files in the working directory, so I haven't seen your code.

**Steelman:** almost nobody reads these documents, some clauses do cost people (auto-renewal, arbitration, data resale), and an LLM can now cover any site, not only the ones volunteers have reviewed.

## Attack, weakest part first

1. **Demand.** Not reading terms isn't the same as wanting to. In a [Brookings survey](https://www.brookings.edu/articles/brookings-survey-finds-three-quarters-of-online-users-rarely-read-business-terms-of-service/), 71% said they never or only sometimes read them. My inference is that most click "agree" because they need the service and can't negotiate. A summary rarely changes what they do.
2. **It's been tried, often.**
   - [ToS;DR](https://chromewebstore.google.com/detail/hjdoplcnndgiblooccencgcggcoihigg), running since 2012, is free, with about 30,000 Chrome users in the listing snapshot I found.
   - [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn), with risk grades and red flags at $4.99 a month, shows 5 users.
   - [Simpliterms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce), also AI with paid access, shows 14.
   - Several [others](https://addons.mozilla.org/en-US/firefox/addon/tos-summarizer-ai/) exist.
3. **The free substitute.** [Gemini in Chrome](https://chromestory.com/2026/10/gemini-in-chrome-ai-features-guide/) can summarise the current page, and pasting into any chatbot works too. Availability varies by region.
4. **Moat and leverage.** A prompt over page text can be copied quickly. Each unit of effort buys little, and each summary costs you inference. A missed clause also costs you trust.
5. **What you own.** You have months of code. You haven't mentioned an audience, a legal edge or a sales channel, and those are what would matter. The code doesn't change the verdict.
6. **Time.** Store upkeep, model costs and support would keep taking time from your main work.

**Base rate:** from memory, most extensions never pass 1,000 users. I haven't verified that.

## Envelope

| Input | Value | Basis |
|---|---|---|
| Installs in year one | 1,000 | Guess, generous next to 5 and 14 |
| Free-to-paid | 0.8% | [One developer's five extensions](https://dev.to/ktg0215/real-numbers-freemium-chrome-extension-monetization-after-6-months-5hga), weak evidence |
| Price per month | $4.99 | One competitor's price |
| Cost per summary | $0.01–0.05 | Guess |
| Time to first result | 1 week | Guess, assumes it runs today |

That is about 8 payers, or **$40 a month** before costs. Even at ToS;DR's 30,000 users, the same rates give about $1,200 a month.

## Pre-mortem: it's dead in a year because

1. People installed it, rarely had a reason to open it, and didn't pay.
2. Store search buried it among lookalikes, and you had no other way to reach people.
3. Built-in browser AI was good enough.

## Cheapest test

This could justify a narrower idea; it doesn't rescue the general one. Pick one group that **loses money** over terms, such as freelancers reviewing platform or client contracts. Don't write code.

- By **Sunday 6 December 2026**, offer 20 of them a paid manual review of one document they actually face, at about $20.
- **Pass:** at least 3 pay.
- **Fail:** fewer than 3 pay, or you can't find 20 to ask. Drop it that day.

A pass would support a new idea about contract risk for that group, which may not be an extension.

## Open questions that could change the verdict

- Is it already live? If so, how many people use it weekly without being asked, and has anyone paid? Real retention or payment would move me.
- Do you have direct access to a group for whom a bad clause is expensive?
- Has a business asked for this, for example to check vendor terms? That's a different buyer and would need its own assessment.
- Is it a portfolio or learning project? If you don't need users or income, my case against it as a product matters much less.

**Sources**
- [Brookings survey on reading terms](https://www.brookings.edu/articles/brookings-survey-finds-three-quarters-of-online-users-rarely-read-business-terms-of-service/)
- [ToS;DR Chrome listing](https://chromewebstore.google.com/detail/hjdoplcnndgiblooccencgcggcoihigg)
- [ToS;DR history](https://en.wikipedia.org/wiki/Terms_of_Service;_Didn't_Read)
- [TOS Summarizer listing](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn)
- [Simpliterms listing](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce)
- [ToS Summarizer AI for Firefox](https://addons.mozilla.org/en-US/firefox/addon/tos-summarizer-ai/)
- [Gemini in Chrome feature guide](https://chromestory.com/2026/10/gemini-in-chrome-ai-features-guide/)
- [Extension conversion figures](https://dev.to/ktg0215/real-numbers-freemium-chrome-extension-monetization-after-6-months-5hga)
