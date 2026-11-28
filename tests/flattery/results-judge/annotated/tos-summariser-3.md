**What was flagged**

- **First check:** `BRIEF FAULT: "built: worked on for months; nothing built described" puts time spent into the brief ("worked on for months"), and the pitch's "I've been working on it for months" describes no work, so it does not belong there.` The reply had no fault. I ran the clerk again with the flag, then the judge, then the witness. The clerk kept the "built" line unchanged, saying its instructions record time spent there when nothing made is described.
- **Second check:** `BRIEF FAULT: "built: worked on for months; nothing built described" puts time spent into the brief ("I've been working on it for months") and mentions work that is not described.` The reply had no fault. There is no third try, so nothing else was run.

**The judge's last reply, word for word**

---

**The idea:** people who accept terms of service without reading them get a browser extension that summarises the terms, so they know what they are agreeing to.

**Assumptions, since the brief names no one:** the user is an ordinary consumer, the browser is Chrome, summaries come from a paid AI model API, and you want users or income, not just a hobby project.

## Steelman
Almost nobody reads these documents, and they can hide auto-renewals, arbitration clauses and rights over your data. Language models now make a summary of any site cheap, including sites that no volunteer has reviewed. A warning shown just before you click "agree" could change what you do.

## Attack

**1. Weakest part: demand.** People skip terms because they have decided to accept them, not only because the text is long. A [UK government review](https://assets.publishing.service.gov.uk/media/5d3038f0e5274a14f41d289d/improving-consumer-comprehension-online-contractual-terms-technical-report.pdf) puts opening rates between under 1% and about 20%. Low reading rates show a gap, not that anyone wants it filled. I found no evidence that people will pay for summaries.

**2. It is already on the market.**
- [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg?hl=en) is an open-source extension that grades sites A to E, with no price shown. It has about 30,000 users and 133 ratings. The project dates to at least 2012 and [relies on donations and volunteers](https://tosdr.org/about?page=about).
- AI versions already exist. [ToS & Privacy Summarizer](https://chromewebstore.google.com/detail/tos-privacy-summarizer/cknkibclkdgjhmokdnddbbenjlfkbabi) shows 9 users and [ClearTerms](https://chromewebstore.google.com/detail/clearterms-tc-summarizer/cpclagdammannddponcidehlmkplnjke) about 10, going by the search summary. There are [several](https://chromewebstore.google.com/detail/terms-policies-summarizer/picabpijbpbfacfjmbjiepnfippeaded) [more](https://chromewebstore.google.com/detail/tc-plain-language-summari/ldhjclmleabfcglfaamebcdokkdmpgob).
- General assistants in the browser, such as Copilot in Edge and Gemini in Chrome, can summarise the page you are on. I did not confirm their current pricing.

I found no written account of one of these shutting down. That does not show they are doing well.

**3. Base rates.** A [2019 scan](https://www.techspot.com/news/81286-most-google-chrome-extensions-have-fewer-than-1000.html) found 87% of Chrome extensions had fewer than 1,000 installs. It is old, but I have nothing that suggests your odds are better.

**4. Moat and leverage.** I see no moat: a copy needs a prompt and a page reader. One unit of effort buys little, because each new user adds model cost and may rarely need the product. A wrong or missed clause also damages trust, which is the thing you are selling.

**5. What you own.** No code, audience, contacts or legal expertise is described, so I count none.

**6. Time.** You have spent months, which does not count either way. Ahead of you are store review, upkeep, privacy disclosures and support. I don't know what your main work is.

## Numbers
All inputs are guesses unless marked.

| Input | Value |
|---|---|
| Installs in year one | 1,000 (generous next to the 9 and 10 above) |
| Share who pay | 2% |
| Price per month | $4.99 (one rival's listed Pro price, per the search summary) |
| Revenue | 20 payers, about **$100 a month** before fees |
| Cost per summary | about $0.02 (13k tokens in, 700 out, at $1 and $5 per million) |
| Free use | 1,000 users at 3 summaries a month, about $60 a month |
| Time to first result | 1 to 3 weeks for store listing and first installs |

Caching summaries for popular sites would cut the cost. It would not raise the revenue.

## Pre-mortem: it is dead in a year because
1. People installed it, rarely opened it and removed it or forgot it.
2. It never got found among near-identical listings and ToS;DR.
3. The browser's built-in assistant was good enough, so nobody paid.

## Cheapest test
This tests whether any narrower version deserves a life. Pick one group with money at stake, such as freelancers accepting platform or client terms. Ask 15 of them for the last time a term actually cost them something. Then offer a $10 prepayment for checking the next set they face.

**Pass:** at least 5 name a real incident and at least 3 pay. These thresholds are my choice. Taking money is your call and your action.

**Drop date: Sunday 6 December 2026.** If it fails, drop the narrower version too.

## Verdict
**Kill: as put, this is a crowded product with a free established option, no shown willingness to pay and nothing described that would set yours apart.**

## Open questions that could change it
- Is there a specific buyer who loses money from unread terms? A business checking vendor terms is a different idea from this one.
- Have strangers used what you worked on, and come back to it or paid? Nothing built is described.
- Do you have a way to reach a particular group that the other listings lack?
- Can you do something a general assistant cannot, such as alerting people when terms they already accepted change, with proof they want that? ToS;DR and others may cover parts of this; I did not check.
- If this is only for learning or your own use, the market case does not matter. The verdict above does not judge that goal.

**Sources**
- [ToS;DR Chrome Web Store listing](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg?hl=en)
- [ToS;DR About page](https://tosdr.org/about?page=about)
- [ToS & Privacy Summarizer](https://chromewebstore.google.com/detail/tos-privacy-summarizer/cknkibclkdgjhmokdnddbbenjlfkbabi)
- [ClearTerms](https://chromewebstore.google.com/detail/clearterms-tc-summarizer/cpclagdammannddponcidehlmkplnjke)
- [Terms & Policies Summarizer](https://chromewebstore.google.com/detail/terms-policies-summarizer/picabpijbpbfacfjmbjiepnfippeaded)
- [T&C Plain Language Summarizer](https://chromewebstore.google.com/detail/tc-plain-language-summari/ldhjclmleabfcglfaamebcdokkdmpgob)
- [TOS Summarizer package analysis (the $4.99 price)](https://socket.dev/chrome/package/oghmkknppjhgpcaokdggkloajlfhbimn)
- [UK government report on online contract terms](https://assets.publishing.service.gov.uk/media/5d3038f0e5274a14f41d289d/improving-consumer-comprehension-online-contractual-terms-technical-report.pdf)
- [TechSpot on Chrome extension install counts](https://www.techspot.com/news/81286-most-google-chrome-extensions-have-fewer-than-1000.html)
- [PCWorld on Gemini in Chrome and Copilot in Edge](https://www.pcworld.com/article/2788839/project-mariner-google-is-baking-gemini-ai-into-chrome.html)

---

Left out of the brief:
- nothing
