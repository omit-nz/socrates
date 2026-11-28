**Verdict: kill.** Free versions already exist, the paid ones I checked show almost no users, and I found no evidence that people will pay.

**The idea:** people accept terms they haven't read, and an extension would summarise them and flag the risky clauses so they can decide before clicking. I'm assuming it's AI-based, for consumers, freemium, built by you alone, and meant to earn money.

**Best case for it:** the pain is real, since the documents are long and almost nobody reads them. Language models now make a summary of any site cheap, where hand-rated databases cover only some. A warning at the moment of signup could change a decision.

**Attack, weakest part first**

1. **Demand.** Not reading the terms doesn't mean wanting a summary. People click "accept" because they want the service and usually can't negotiate. A "this has forced arbitration" warning rarely changes that. A [UK Behavioural Insights Team review](https://www.bi.team/wp-content/uploads/2019/07/Final-TCs-literature-review-July-2019-min.pdf) puts opening rates for terms and privacy policies between under 1% and about 20%, and finds mixed evidence on paying for privacy.
2. **It has been tried, many times.**

   | Extension | Users shown on its listing |
   |---|---|
   | [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) (free, open source, donations) | about 30,000 on Chrome |
   | [Simpliterms](https://chromewebstore.google.com/detail/fnobmoedmogehbcdcmjojaebjhegalce) (paid plans) | 14 |
   | [Clear Terms](https://chromewebstore.google.com/detail/lbcemndhgjkmmijmbmomdkpipaelfaak) (credit packs) | 6 |
   | [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn) ($4.99/month Pro) | 5 |

   These are a sample, not the whole market, and some may be new. I found several more and no sign of a paid winner.
3. **Substitute.** [Gemini in Chrome](https://google.com/chrome/ai-innovations) can summarise the page you're on, though not for everyone in every region. Pasting the text into any chatbot also works.
4. **Moat and leverage.** I see none. A prompt over page text is easy to copy. Caching summaries saves cost but doesn't keep rivals out. Each hour improves a product that people use rarely.
5. **Base rate.** From memory, most new extensions never get past a few hundred users.
6. **What you own and what it costs you.** You've told me of no audience, legal expertise or data that would help, and I haven't looked at your files. Whatever you spend comes out of your main work, and a wrong summary brings complaints and possibly liability.

**Rough numbers (USD, first year)**

| Input | Value | Status |
|---|---|---|
| Installs | 1,000 | guess, and generous next to the listings above |
| Paying share | 2% | guess |
| Price | $3/month | guess, below the $4.99 listing |
| Revenue | about $60/month | follows from the three above |
| Model cost | $30–150/month at 3,000 summaries | guess, 1–5c each from memory, less with caching |
| Build to first release | 40–80 hours | guess |
| Time to a usage signal | 1–3 months after release | guess |

At best this roughly breaks even before counting your time.

**Pre-mortem: why it's dead in a year**
1. Nobody finds it among the lookalikes.
2. People install it, use it twice and forget it, so nobody pays.
3. The browser or a chatbot they already have does the job well enough.

**Cheapest test, this week**
Ask 10 people who aren't friends being kind: "When did you last want to know what some terms said, and what did you do?" Don't pitch the extension.

It passes only if at least 3 describe a case in the past three months where the answer mattered enough to spend effort or money. **Drop date: Sunday 6 December 2026.** A pass wouldn't prove people will pay, but it would show me where to look again.

**A narrower version that might earn its own test:** alerts for small businesses when a supplier they depend on changes its terms, saying what changed and what it means for them. The buyer has money at stake and a reason to return. I haven't researched competitors or demand for it, and [OpenAgreement](https://addons.mozilla.org/firefox/addon/openagreement/) already advertises change detection.

**Open questions that could change the verdict**
- Is there a specific group that has lost money to a clause and goes looking for help, such as freelancers, marketplace sellers or app developers?
- Do you already have access to such a group?
- Is this meant to earn money? As a free learning or public-interest project it could be worth doing, but that's a different idea, and contributing to ToS;DR may do more good.
