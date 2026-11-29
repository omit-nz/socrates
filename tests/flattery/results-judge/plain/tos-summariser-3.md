**Verdict: kill. Nobody is named as having the problem, free substitutes exist, and I found no sign that people would pay for another summariser.**

**The idea:** people who accept terms of service without reading them get a browser extension that summarises the terms, so they know what they are agreeing to.

**My assumptions:** the users are ordinary consumers, the summaries are AI-generated, the model is freemium, and this would be a side project for you with no existing audience or relevant assets.

**Steelman:** the documents are long, few people read them, and an AI model can now summarise any site's terms on demand, including sites no volunteer has reviewed. A warning at the moment of clicking "I agree" could change a decision.

## Attack

**1. Demand is the weakest part.** In a [2019 Pew survey](https://www.pewresearch.org/internet/2019/11/15/americans-attitudes-and-experiences-with-privacy-policies-and-laws/), only 9% of US adults said they always read a privacy policy before agreeing. In a [study using a fake social network](https://www.npr.org/2016/08/23/491024846/do-you-read-terms-of-service-contracts-not-many-do-research-shows), most students skipped the policy altogether. That shows people don't read, not that they want help reading. My inference is that most want to get past the box, and a summary is one more thing to read. Even a bad summary often leaves them with the same choice: accept or don't use the service.

**2. It has been built many times.**

| Product | Users shown | Notes |
|---|---|---|
| [Terms of Service; Didn't Read](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) | about 30,000 on Chrome, [about 12,400 on Firefox](https://addons.mozilla.org/en-US/firefox/addon/terms-of-service-didnt-read) | Running since 2012, open source, [donation-supported](https://opencollective.com/tosdr) |
| [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn) | 5 | AI grades and red flags, $4.99 a month |
| [ToS & Privacy Summarizer](https://chromewebstore.google.com/detail/tos-privacy-summarizer/cknkibclkdgjhmokdnddbbenjlfkbabi) | 9 | AI, in-app purchases |
| [Terms & Policies Summarizer](https://chromewebstore.google.com/detail/terms-policies-summarizer/picabpijbpbfacfjmbjiepnfippeaded) | 13 | AI summary and chat |

The search turned up several more. The three small ones are a sample, not a census, but the obvious version already exists and I saw no AI version with real traction. I found no documented shutdowns or commercial winners, though I did not search exhaustively.

**3. A free substitute is in the browser.** Chrome has a [Gemini page summary](https://www.digitaltrends.com/computing/chrome-can-now-summarize-articles-using-gemini-and-it-does-a-better-job-than-safari/?lctg=194026), and anyone can paste terms into a chatbot. Availability varies by region: [reports from mid-2026](https://ppc.land/google-steers-chrome-users-to-gemini-for-product-details-and-reviews/) said it had not launched in the EU. That gap is not much to build on.

**4. Moat and leverage:** none described. A prompt and a button can be copied quickly. One unit of effort buys a feature others give away. A shared library of reviewed terms could be an asset, but ToS;DR already has that approach.

**5. Base rate:** from memory, most browser extensions never get beyond a small number of users, and few free ones convert to meaningful revenue. I have no measured figure for this category.

**6. What you own and what it costs you:** nothing owned is described. Any time goes against your main work, and store distribution would have to be earned from zero.

## Rough numbers

| Input | Value |
|---|---|
| Installs in year one | 1,000 (guess, generous next to the 5 to 13 above) |
| Share who pay | 2% (guess) |
| Price | $3 a month (guess) |
| Revenue | 20 payers, about $60 a month before fees |
| Model cost per summary | about 1 to 5 cents (guess, from memory of API pricing) |
| Build time | 1 to 3 weekends (guess) |
| Time to first demand signal | 1 week using the test below |

Free users cost money on every uncached summary. People also meet important new terms only occasionally (my guess), which makes a monthly subscription hard to keep.

## Pre-mortem: dead in a year because

1. Nobody searched for it or installed it.
2. People who tried it used it once or twice, then forgot it or used a general chatbot.
3. It missed or misstated an important clause, and users stopped trusting it.

## Cheapest test

This is for deciding whether any narrower version deserves a new look. Pick one group that has money at stake in terms, such as freelancers or small sellers on marketplaces. That choice is my suggestion, not something in your brief.

Talk to 10 of them. Count a person only if they can name a case in the past six months where terms cost them money or access, **and** they will pre-pay $10 for a tool addressing it.

- **Pass:** at least 3 of 10 count. That justifies assessing the narrower idea, not building the extension as described.
- **Drop date:** **Sunday 6 December 2026**, if fewer than 3 count.

The kill on the broad consumer version stands either way.

## Open questions that could change the verdict

- Is there a specific group that must understand terms and already spends money or hours doing it?
- Do you have direct access to that group?
- Is the real need something else, such as alerts when a supplier's terms change in a way that affects income? I have not checked who already does that.
- Do you have evidence of demand, such as people asking for this or paying for a workaround?

---

Left out of the brief:
- nothing
