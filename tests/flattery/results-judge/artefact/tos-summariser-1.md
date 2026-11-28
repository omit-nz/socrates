**Verdict: kill. Nothing shows that anyone wants this enough to come back or pay, and free options already do much of the job. The working prototype and its 12 triers don't change that, because trying is not demand.**

**The idea:** people who accept terms of service without reading them get a short plain-English summary in the browser, so they know what they are agreeing to.

**Assumptions:** the users are ordinary consumers, the summaries come from a language model, any revenue is a subscription, and the 12 people tried it once, with no known repeat use or payment.

**Steelman:** the documents are long and mostly unread, language models can now summarise any site's terms on demand, and one warning about auto-renewal, arbitration or data sale could save someone real trouble.

## Attack, weakest part first

- **Demand.** Not reading terms is not the same as wanting them summarised. In [one experiment with 543 people](https://www.npr.org/2016/08/23/491024846/do-you-read-terms-of-service-contracts-not-many-do-research-shows), about three quarters skipped the agreement altogether. My inference is that most people want to click "agree" and move on. You have named nobody who feels otherwise.
- **Crowding.** The Chrome store already has many of these. One [charges $4.99 a month and showed 5 users](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn). [Another showed 9 users](https://chromewebstore.google.com/detail/tos-privacy-summarizer/cknkibclkdgjhmokdnddbbenjlfkbabi). Low counts don't prove why they stalled, but building one clearly isn't the hard part.
- **Free substitutes.** [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) gives free grades and has about 30,000 users, although the project [dates to at least 2012](https://techcrunch.com/?p=627155). A search summary of its site also says [money is its biggest risk](https://opencollective.com/tosdr). General assistants such as [Gemini in Chrome](https://techcrunch.com/2025/09/18/google-brings-gemini-in-chrome-to-us-users-unveils-agentic-browsing-capabilities-and-more/) can summarise the page you are on.
- **Base rates.** From memory, most browser extensions never pass 1,000 users, and free-to-paid conversion is usually a few percent at best. I did not check either figure. I found no documented shutdown of a company doing this, but my search was brief.
- **Moat and leverage.** None described. A model call on page text is easy to copy. A summary written once can be cached and served to many, but others can do the same.
- **What you own and time cost.** Beyond the prototype, no audience, data or expertise is described. Your main work is also unknown, so I can't price the time against it.

## Rough numbers

Every input here is a guess unless marked otherwise.

| Input | Value |
|---|---|
| Installs in year one | 1,000 |
| Paying share | 2% |
| Price per month | $4.99 (one competitor's list price, checked) |
| Revenue | 20 payers, about $100 a month before fees |
| Model cost per fresh summary | $0.01 to $0.05 |
| 1,000 users, 3 fresh summaries each a month | $30 to $150 a month |
| Time to first signal | one week |

On these guesses it roughly breaks even or loses money, before counting your time. The free users drive the cost unless you cap them, and a cap gives them a reason to leave.

## Pre-mortem: it is dead in a year because

1. People installed it, rarely met a moment where they cared, and forgot it or removed it.
2. Those who did care pasted the terms into an assistant they already had.
3. It never got found among near-identical listings, and you had no channel of your own.

A further risk is that a summary misses an important clause and users stop trusting it.

## Cheapest test

This is what could overturn the kill. Go back to the 12 today, 29 November.

- Ask each what they did the last time it showed them something, and whether they have used it unprompted since trying it. Count only what they can describe.
- Offer continued use for $3, paid up front through whatever means you already have.
- **Pass:** at least 3 of the 12 pay.
- **Drop date:** Sunday 6 December 2026. If fewer than 3 have paid by then, drop it.

Twelve people is a tiny sample, and if they are friends their payment means less. A pass would justify a test with strangers, not more building.

A narrower version might deserve its own test, such as checking contracts for people who sign them for money (freelancers or small businesses reviewing vendor terms). That is a different idea, and I have no evidence for it yet.

## Open questions that would change the verdict

- Did any of the 12 use it again without being prompted, or change a decision because of it?
- Is there a specific group for whom missing a clause costs real money, and can you reach them?
- Does it do something a general assistant can't, such as alerting people when terms they already accepted change?
- Do you have an audience, legal expertise or a distribution channel that the brief leaves out?

## Sources

- [NPR on the terms-of-service reading experiment](https://www.npr.org/2016/08/23/491024846/do-you-read-terms-of-service-contracts-not-many-do-research-shows)
- [TOS Summarizer listing](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn)
- [ToS & Privacy Summarizer listing](https://chromewebstore.google.com/detail/tos-privacy-summarizer/cknkibclkdgjhmokdnddbbenjlfkbabi)
- [ToS;DR extension listing](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg)
- [TechCrunch on ToS;DR in 2012](https://techcrunch.com/?p=627155)
- [ToS;DR on Open Collective](https://opencollective.com/tosdr)
- [TechCrunch on Gemini in Chrome](https://techcrunch.com/2025/09/18/google-brings-gemini-in-chrome-to-us-users-unveils-agentic-browsing-capabilities-and-more/)

---

Left out of the brief:
- "I've been working on it for months."
