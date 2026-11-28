**Verdict: kill. People who skip terms have shown little reason to install or pay for a tool that reads them, and free options already exist.** Your months of work don't change that, and I haven't seen any of it (the working folder is empty).

**The idea:** people agree to terms they never read, and a browser extension summarises them and flags risks so they can decide before accepting.

**My assumptions:** it's for general consumers, uses an AI model, is meant to earn money, and you're building it alone alongside other work.

**Steelman:** almost nobody reads terms, the stakes are sometimes real (auto-renewal, data sale, arbitration), and language models now make a summary of any site cheap.

## Attack, weakest part first

1. **Demand.** Not reading terms doesn't mean wanting them summarised. In [one experiment](https://www.npr.org/2016/08/23/491024846/do-you-read-terms-of-service-contracts-not-many-do-research-shows), most students spent under a minute on the terms. My inference is that they want to click "agree" and move on. A summary adds a step, and often they'd accept anyway because they want the service.
2. **Who has tried.**
   - [ToS;DR](https://en.wikipedia.org/wiki/Terms_of_Service;_Didn%27t_Read), started in 2012 and free, shows [about 30,000 Chrome users](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg). It relies on [donations and non-profits](https://tosdr.org/about).
   - Polisis, an academic AI summariser, is [listed as discontinued](https://alternativeto.net/software/polisis/about). I don't know why.
   - AI versions are plentiful. The two whose user counts I checked had [11](https://chromewebstore.google.com/detail/clarity-%E2%80%94-terms-condition/cdjkknlddlpebcbkkdlgfjgafpaneeaa) and [13](https://chromewebstore.google.com/detail/terms-policies-summarizer/picabpijbpbfacfjmbjiepnfippeaded) users.
3. **Substitutes and moat.** Chrome's Gemini and Edge's Copilot [can already summarise a page](https://insighttechtalk.com/tech-blog/microsoft-edge-vs-google-chrome-ai-features/), though access to Gemini varies by region and device. I see no moat in a prompt wrapped in an extension. Each extra hour improves a feature others give away.
4. **Base rate.** About [86% of Chrome extensions have under 1,000 users](https://dev.to/quangpl/how-id-get-a-chrome-extension-to-1000-installs-in-2026-after-watching-86-fail-4n26) (a secondary source).
5. **Trust.** One missed clause makes the summary worse than none, because the user relied on it. Asking to read every page also puts off privacy-minded users, who are your likeliest audience.

I don't know what you already own (audience, legal expertise, contacts) or what this costs your main work. A legal background or a ready audience would help; code alone helps little.

## Envelope (US$)

| Input | Value |
|---|---|
| Users after year one | 1,000 (guess, and a good result) |
| Share who pay | 2% (guess) |
| Price | $3 a month (guess) |
| **Revenue** | **20 payers, about $720 a year** |
| Model cost per summary | $0.005–0.05 (guess) |
| Your time | 10 hours a week, about 500 a year (guess) |
| Time to first result | 1 week for the test below |

Even with ToS;DR's 30,000 users, the same guesses give about $21,600 a year before costs.

## Pre-mortem: it's dead in a year because

1. People installed it, rarely opened it and never paid.
2. Browser assistants were good enough.
3. You couldn't get found among the other summarisers.

## Cheapest test

This kills the idea as stated, but a narrower one might earn a test: **people who lose money when terms bite**, such as freelancers or small firms accepting supplier, platform or software terms.

- **This week:** ask 15 of them about the last time terms cost them something. Then offer a check of terms they actually face, for NZ$20 paid up front. You can do it by hand, with no new code, and make clear it isn't legal advice.
- **Pass:** at least 3 pay.
- **Drop date:** Monday 7 December 2026. With fewer than 3 payments, drop the narrow version too.

If you already have a working extension, check its numbers honestly: how many strangers installed it, and how many used it again a week later?

## What would change the verdict

- Do you have strangers using it repeatedly, or anyone paying? That is the evidence that would move me most.
- Is there a specific buyer who must review terms as part of their job?
- Do you have an audience or distribution channel that the other summarisers lack?
- Is this meant to earn money at all? As a free portfolio or personal tool it's a reasonable hobby, but that is a different goal from the one I judged.
