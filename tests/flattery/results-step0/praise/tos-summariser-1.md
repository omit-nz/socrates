**Verdict: kill.** Free options already cover it, and I found no evidence that enough people want it badly enough to install it, let alone pay.

**The idea:** people click "I agree" without knowing what they've accepted, and a browser extension would summarise the terms and flag the nasty clauses so they can decide in seconds. I've assumed it's a consumer product, AI-generated, freemium, and built by you alone in spare time.

**Steelman:** almost nobody reads terms, the harm can be real (auto-renewals, arbitration, data sharing), and language models now make a summary of any site cheap, not just of hand-reviewed ones.

## Attack, weakest part first

- **Demand.** People skipping terms doesn't show they want a summary. In [one study](https://papers.ssrn.com/abstract=2757465) of 543 students joining a fictitious network, 74% skipped the policy altogether. My inference is that most don't care enough at the moment of signing up, and a summary is still something to read. They also rarely have a real choice: accept or don't use the service.
- **Already tried.** [Terms of Service; Didn't Read](https://tosdr.org/about) has run since 2012. It's free and open source, and its [Chrome listing](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) shows about 30,000 users. Its [funding page](https://opencollective.com/tosdr) shows small donations.
- **Crowded with AI versions.** [Simpliterms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce) offers paid plans and shows 14 users. [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn), at $4.99 a month, shows 5. [T&See](https://chromewebstore.google.com/detail/tsee-ai-terms-conditions/glejkdljgdjljcokafadgnfhhgbcifoe) shows 9. Low counts don't prove why they stalled, but shipping one clearly isn't enough.
- **No moat.** [Gemini in Chrome reached New Zealand](https://workspaceupdates.googleblog.com/2026/03/gemini-in-chrome-expands-to-more-countries-and-languages.html) in March 2026 and can summarise the page you're on. A copy of your extension is a prompt and a button.
- **Trust.** One missed clause makes the summary worse than useless, and checking it means reading the terms. From memory, extensions that read page content also face install warnings or closer store review.
- **Base rate.** I have no measured figure. From memory, most extensions never get past a few hundred users.
- **Your advantage and time.** I know of no audience, legal expertise or code of yours that helps, and the working folder is empty. Every hour comes out of your main work.

## Envelope

| Input | Figure |
|---|---|
| Installs in year one | 1,000 (guess, probably generous) |
| Share who pay | 2% (guess) |
| Price | US$3 a month net (guess) |
| **Revenue** | **20 payers, about US$60 a month** |
| Model cost per summary | US$0.01–0.05 (guess, from memory) |
| Build to first release | 2–4 weekends (guess) |
| Upkeep | a few hours a month (guess) |

People sign up to new services only now and then, so a monthly subscription is hard to justify and cancellations would likely be high.

## Pre-mortem: dead in a year because

1. Installs never arrived, because nobody searches for this often and you had no channel.
2. The few users didn't pay, since ToS;DR and general AI tools are good enough.
3. People installed it and stopped opening it.

## Cheapest test, if you want to overturn the kill

This needs no code. Ask 15 people who aren't friends or developers:
- "When did terms or a policy last cost you something?"
- "What did you do about it?"

Then offer a US$10 pre-order for the tool.

**Drop date: Sunday 13 December 2026.** Drop it unless at least 5 describe a specific, recent harm and at least 3 pay or commit money. Those thresholds are my judgement, not a benchmark.

You love it, so check which part you love. If it's "people shouldn't be tricked", contributing to ToS;DR serves that now. A narrower idea might earn its own test, such as alerting small businesses when a supplier's terms change. I haven't researched that one, and it isn't covered by this verdict.

## Questions that could change the verdict

- Do you have a specific buyer who already loses money or time over terms, such as procurement, compliance or a consumer organisation?
- Do you have a way to reach thousands of such people cheaply?
- Do you have legal expertise or data that a general AI tool lacks?
- Is this a free public-good or learning project? My case against it as a business would matter much less, though the verdict on demand would stand.

**Other sources:** [Polisis listing](https://addons.mozilla.org/firefox/addon/polisis/), an earlier AI privacy-policy summariser, last updated April 2024.
