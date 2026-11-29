**Verdict: kill.** Free tools already do this, the newer ones I checked have almost no users, and I found no evidence anyone will pay. You loving it isn't evidence either way.

**The idea:** people accept terms they haven't read, and an extension would tell them in plain words what's risky before they click "agree".

**My assumptions:** it's for ordinary consumers, uses an LLM, is freemium, and you'd build it alone on the side. I know nothing about your skills, audience or main work.

**Steelman:** the problem is real. In a [Brookings survey](https://www.brookings.edu/articles/brookings-survey-finds-three-quarters-of-online-users-rarely-read-business-terms-of-service/), about 71% read terms only sometimes or never. LLMs can now cover any site, not just ones volunteers have reviewed.

## The attack

**1. Demand, the weakest part.** Not reading terms doesn't mean wanting a summary. Many people skip them because they've decided to accept anyway, and a summary rarely changes that: they still want the service and can't negotiate. This is my reasoning, not a measured finding.

**2. It has been tried repeatedly.** Store figures are snapshots:

| Product | Users | Note |
|---|---|---|
| ToS;DR, Chrome ([listing](https://chromewebstore.google.com/detail/hjdoplcnndgiblooccencgcggcoihigg)) | about 30,000 (search summary; direct fetch failed) | Free, open source, started [2012](https://en.wikipedia.org/wiki/Terms_of_Service;_Didn%27t_Read) |
| ToS;DR, [Firefox](https://addons.mozilla.org/en-US/firefox/addon/terms-of-service-didnt-read) | about 12,000 | Asks for donations |
| [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl) | 49 | AI |
| [Simpliterms](https://chromewebstore.google.com/detail/fnobmoedmogehbcdcmjojaebjhegalce) | 14 | AI, paid options |
| [TermsDigest](https://chromewebstore.google.com/detail/termsdigest/elkhddigpcopldfijeaedkehfacdegeh) | 7 | AI, hover summaries, in-app purchases |

ToS;DR shows some people want this, but not that they'll pay.

**3. Base rates.** A [2024 DebugBear analysis](https://www.debugbear.com/blog/counting-chrome-extensions) puts the median Chrome extension at 17 users, with 70% under 100.

**4. No moat.** A copy is a prompt and a button. [Gemini in Chrome](https://techcrunch.com/2025/09/18/google-brings-gemini-in-chrome-to-us-users-unveils-agentic-browsing-capabilities-and-more/) already summarises pages, and anyone can paste terms into a chatbot. One unit of your effort buys little that lasts.

**5. What you own, and your time.** Unknown. An audience that already cares about contracts or privacy would help most. Without one, expect the time to go on getting installs and maintaining it, not on the first build.

## Envelope numbers

All inputs are guesses.

| Input | Guess |
|---|---|
| Installs in year one | 500 (well above the small AI tools above) |
| Share who pay | 2% |
| Price | US$2 a month |
| Summaries per user per month | 3 |
| Model cost per summary, no caching | US$0.03 |
| Build time to first version | 2–4 weekends |

That gives 10 payers and at most **US$240 a year in revenue**, against about **US$540 a year in model costs**. Caching would cut the cost a lot, but wouldn't make the revenue worth your weekends.

## Pre-mortem: why it's dead in a year

1. People install it, use it twice and forget it, because signing up to things is occasional and the summary doesn't change what they do.
2. Nobody finds it among the similar listings, or they use the AI already in their browser.
3. It misses or invents a clause, or flags the same boilerplate everywhere, and users stop trusting it.

## Cheapest test this week

No code. This is the one thing that could show I'm wrong.

- Find 10 people outside your friends and family. Ask for the last time terms cost them something or made them hesitate, and what they did.
- Offer anyone with a real story a manual summary of terms they're about to accept, for NZ$5.
- **Pass:** at least 3 describe a specific case from the past six months, and at least 2 pay.
- **Drop date: Sunday 6 December 2026.** If it misses either bar, drop it.

A pass would justify another look, not a build.

## What would change the verdict

- Is there a group for whom a missed clause costs real money, such as freelancers with client platforms or small firms checking supplier terms? That is a different, narrower idea that might earn its own test. I haven't researched its competitors.
- Do you already reach thousands of people who care about this?
- Do the small tools have few users because nobody wants them, or because nobody has marketed them? I can't tell from listings.
- Has any summariser got meaningful paying users? My searches found none, and no willingness-to-pay data, but they weren't exhaustive.
