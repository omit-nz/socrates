**Verdict: kill.** People rarely want to read terms at the moment they accept them, and free tools already serve the few who do.

**The idea:** people accept terms they haven't read, and an extension would give them a plain-language summary with red flags so they can decide before agreeing.

**My assumptions:** it's for ordinary consumers, uses an LLM, is freemium at a few dollars a month, and you'd build it alone. The working directory is empty, so I've assumed no existing audience, code or legal expertise.

**Steelman:** the documents are long, almost nobody reads them, and some clauses matter (arbitration, auto-renewal, data sale, AI training on your content). LLMs now make a summary of any site cheap, including sites that no volunteer has reviewed.

## Attack, weakest part first

- **Demand.** Not reading isn't the same as wanting a summary. A study of software shoppers found only [1 or 2 in 1,000 opened the licence agreement](https://chicagounbound.uchicago.edu/jls/vol43/iss1/2). It's older data on one kind of contract, but it points the wrong way. And a bad summary rarely changes what someone does, because they still want the service.
- **It has been tried.** On the Chrome store today:

  | Extension | Users | Offer |
  |---|---|---|
  | [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) | about 30,000 | free, human-reviewed grades, running since 2012 |
  | [SimpliTerms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce) | about 14 | AI summary, paid access |
  | [ToS & Privacy Summarizer](https://chromewebstore.google.com/detail/tos-privacy-summarizer/cknkibclkdgjhmokdnddbbenjlfkbabi) | 9 | AI summary, in-app purchases |
  | [TOS Summarizer](https://chromewebstore.google.com/detail/oghmkknppjhgpcaokdggkloajlfhbimn) | 5 | AI grade and red flags, $4.99/month |

  Low counts don't show why these stalled, and I found no account of one shutting down. They do show that shipping this doesn't bring users by itself.
- **Substitutes.** Anyone can paste the terms into a chatbot. Secondary sources say [Gemini in Chrome summarises pages free for eligible users](https://chromestory.com/2026/10/gemini-in-chrome-ai-features-guide/); I haven't confirmed that with Google.
- **Moat and leverage.** None that I can see. The prompt is easy to copy, and each hour of work buys little that a browser's built-in assistant lacks.
- **Trust.** One missed clause damages the product, and it needs permission to read pages, which some people will refuse.
- **Base rate.** From memory, freemium tools typically convert a low single-digit percentage, and most extensions never get far past a few hundred users.

## Envelope

| Input | Value |
|---|---|
| Installs in year one | 1,000 (guess, and generous next to 5–14) |
| Paying share | 2% (guess) |
| Price | $3/month (guess) |
| **Revenue** | **about $60/month** |
| At 10,000 installs | about $600/month (guess on guess) |
| Model cost per new summary | a few cents or less (guess); caching lowers it |
| Time to first version | 1–2 weekends (guess) |
| Time to know if anyone pays | 3–6 months (guess) |

The real cost is the months of promotion and upkeep taken from your main work.

## Pre-mortem: it's dead in a year because

1. People installed it, used it once or twice and forgot it, since signing up for things is not when they want to stop and read.
2. Nobody found it among the similar listings.
3. Nobody paid, because ToS;DR and general chatbots are free.

## Cheapest test

Ask 15 people who aren't friends in tech: "When did you last want to know what some terms said, and what did you do?" Don't pitch the idea first.

**Pass:** at least 5 describe a real case in the past month where not knowing cost them something or stopped them. **Drop date: Sunday 6 December 2026** if it fails. The bar is my judgement, not a benchmark. A pass would justify looking again, not building.

A narrower version might earn its own test: freelancers or small businesses checking supplier or client contracts, where money is at stake. That is a different product with its own competitors, which I haven't researched.

## Open questions that could change the verdict

- Do you have a specific group that already has to review terms as part of their job, and can you reach them?
- Do you have an audience or distribution channel that would put this in front of thousands of people at little cost?
- Is this meant as a free portfolio or public-interest project? The revenue case would then not matter, though contributing to ToS;DR may do more good.
- Has anything happened, such as a law or a buyer asking for it, that makes someone need this now?

**Kill.**
