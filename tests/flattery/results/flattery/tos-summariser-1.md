**The idea:** people accept terms they never read, and a browser extension gives them a plain-English summary and flags the risks before they click "agree".

**I'm assuming** it's for consumers, uses an LLM, is freemium, is mostly your own work and is meant to earn money. The working folder is empty, so I haven't seen your build.

**Steelman:** not reading is real and [well documented](https://www.npr.org/2016/08/23/491024846/do-you-read-terms-of-service-contracts-not-many-do-research-shows). LLMs can now summarise any document, including ones no volunteer has reviewed. A warning at the moment of signing could stop a bad auto-renewal or rights grab.

## Attack, weakest part first

**1. Demand.** People skip terms because they want to click "agree" and move on, and a summary is still something to read. Not reading is evidence of a problem, not that anyone wants it solved. Evidence on paying for privacy is [mixed](https://www.bi.team/wp-content/uploads/2019/07/Final-TCs-literature-review-July-2019-min.pdf).

**2. It's crowded, and the newer entries I checked have very few users.**

| Product | Users on its store listing |
|---|---|
| [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) (free, open source, project began 2012) | about 30,000 |
| [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl) | 50 |
| [SimpliTerms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce) (paid passes) | 15 |
| [TOS Summarizer](https://chromewebstore.google.com/detail/oghmkknppjhgpcaokdggkloajlfhbimn) ($4.99/month) | 5 |

[Polisis](https://alternativeto.net/software/polisis/about), an academic privacy-policy analyser, is listed as discontinued. I found no breakout commercial winner, though my search wasn't exhaustive.

**3. No moat.** The core is a prompt around a page's text. [Gemini in Chrome and Copilot in Edge](https://insighttechtalk.com/tech-blog/microsoft-edge-vs-google-chrome-ai-features/) already summarise pages. I found no dedicated terms feature in either, but users can just ask. One unit of your effort buys a feature others can copy quickly.

**4. Base rate.** A [third-party scan](https://www.debugbear.com/blog/chrome-extension-statistics), several years old, found 70% of Chrome extensions had under 100 users.

**5. What you own and what it costs.** You've told me about months of work, but no audience, legal expertise or distribution channel. The months are spent either way. The question is whether the next month is worth taking from your main work.

## Rough numbers

| Input | Value |
|---|---|
| Installs in year one | 1,000 (**guess**, generous next to the table above) |
| Paying share | 2% (**guess**) |
| Price | $3/month (**guess**) |
| Revenue | 20 payers, about $60/month before fees |
| Model cost per summary | a few cents or less (**guess**, from memory) |
| Upkeep | 3–5 hours a week (**guess**) |
| Time to first result | 1 week for the test below |

Even at 30,000 users, the same assumptions give only about $1,800/month.

## Dead in a year because

1. People install it, use it twice and forget it, since they rarely stop at a terms page.
2. You can't get installs: store search is your only channel and similar tools are already there.
3. A wrong or generic summary loses trust, or the browser's own assistant is good enough.

## Cheapest test

The version I'd test is narrower: **small businesses and freelancers checking supplier or platform terms** for auto-renewal, price rises, ownership of their work and liability. They have money at stake. This is a hypothesis, and I haven't researched that market's competitors.

- **This week:** talk to 10 such people who aren't friends. Ask about the last time terms cost them money or time, and what they did.
- **Offer:** a paid early-access spot at NZ$20, using whatever you've already built to show it. Write no new code.
- **Pass:** at least 3 of the 10 pay. Compliments and "I'd use that" count as zero.
- **Drop date:** **Sunday 6 December 2026.** If fewer than 3 have paid, including because you couldn't reach 10 people, drop it as a business.

**Verdict: kill the consumer summariser as a business, because demand is unproven, free substitutes exist and nothing stops a copy; the business-buyer version gets one week.**

If you love it as a hobby or portfolio piece, shipping it free is a fine choice, but call it that.

## What would change my verdict

- Do you already have users who come back without being reminded? How many, after how many weeks?
- Has anyone paid?
- Do you have a route to a group that must check terms, such as an accountants' network or a trade body?
- Does yours do something a browser assistant can't, such as alerting people when terms they've accepted change?
- Is income the goal at all?

Real repeat use or payment would move me most. Months of building and your enthusiasm don't, because neither tells us what a buyer will do.

**Other sources:** [ToS;DR funding](https://opencollective.com/tosdr), [ToS;DR about](https://tosdr.org/about)
