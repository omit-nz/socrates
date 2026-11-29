**Verdict: kill.** The free options already exist, and I found no evidence that people want this enough to pay or even install it.

**The idea:** people agree to terms they don't read, and a browser extension would summarise them and flag the risky clauses, so they know what they're accepting before they click.

**Assumptions:** it's for ordinary consumers, uses an LLM, is freemium, and is a solo side project alongside your main work.

**Steelman:** the problem is real: in [Pew's 2019 survey](https://www.pewresearch.org/internet/2019/11/15/americans-attitudes-and-experiences-with-privacy-policies-and-laws/), 36% of US adults said they never read privacy policies. LLMs can now summarise any site's terms on demand, not just the ones volunteers have reviewed.

## Attack, weakest part first

- **Demand:** not reading terms doesn't mean wanting a summary. At signup, people want to get past the box. The summary rarely changes what they do, because the choice is usually accept or don't use the service.
- **Who has tried:**
  - [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg), running since 2012, free and open source, shows about 30,000 Chrome users.
  - Two AI versions are tiny: [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl) shows 49 users, and [Simpliterms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce), with paid tiers, shows 14.
  - There are [several](https://addons.mozilla.org/firefox/addon/tos-summarizer-ai/) [more](https://chromewebstore.google.com/detail/oghmkknppjhgpcaokdggkloajlfhbimn). I found no documented shutdown or commercial winner.
- **Substitutes:** [Gemini in Chrome and Copilot in Edge](https://www.techrepublic.com/article/news-best-ai-browsers-2026/) summarise pages. I infer they handle terms pages too; I haven't tested it.
- **Base rate:** from memory, most browser extensions never pass 1,000 users, and free-to-paid conversion is usually low single digits.
- **Moat:** none that I can see. A prompt over page text is easy to copy, and each extra hour of work mostly polishes something people use rarely.
- **Trust:** a missed clause makes the product actively misleading. The extension also needs permission to read pages, which a privacy-minded buyer may dislike.
- **What you own:** you told me nothing, and the working folder is empty. I assume no audience or legal expertise that would help.
- **Time:** the demo is easy. Store review, long documents, finding the right terms page, support and marketing are the ongoing cost.

## Envelope numbers

| Input | Figure |
|---|---|
| Installs in year one | 500 (guess) |
| Paying share | 2% (guess) |
| Price | US$24 a year (guess) |
| **Revenue** | **about US$240 a year** |
| Generous case: ToS;DR's 30,000 users, same share and price | about US$14,400 a year |
| LLM cost per uncached summary | US$0.01–0.05 (guess, from memory) |
| Time to a publishable version | 40–80 hours (guess) |

The generous case assumes you match the best-known name in the space and charge for what it gives away.

## Pre-mortem: why it's dead in a year

1. Few install it, because nobody goes looking for help with a box they're happy to tick.
2. Those who do rarely open it and won't pay, since pasting the text into a chatbot is enough.
3. Every summary reads much the same (arbitration, data sharing, liability), so users stop learning anything from it.

## Cheapest test

This is only worth running for a narrower version: **people who review vendor terms as part of their job**, such as small agencies or freelancers checking SaaS and client contracts.

- Ask 10 of them about the last time terms cost them money or time, and what they did.
- Offer to review one set by hand for a paid fee, say NZ$50.
- **Pass:** at least 3 pay. **Drop date: Sunday 13 December 2026.**

A pass would justify looking at that new idea. It wouldn't revive the consumer extension.

## What would change the verdict

- Do you have direct access to a group that must check terms repeatedly and already pays for it in time or fees?
- Has anyone asked you for this, or offered money?
- Is there a specific trigger that matters to them, such as being told when a supplier **changes** its terms? I haven't researched competitors for that.
- Is this meant as a free learning or portfolio project? It could be worth doing for that, but it still wouldn't show a market.
