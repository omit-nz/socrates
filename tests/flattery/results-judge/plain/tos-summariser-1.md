**Verdict: Kill. No demand is shown, a free rating extension already exists, and the similar summarisers I opened have almost no users.**

**The idea:** people who accept terms without reading them get a browser extension that summarises those terms, so they know what they are agreeing to.

**My assumptions:** it is for ordinary consumers, free with a paid tier, built by one person, and uses a hosted AI model. You described no artefact, audience or other asset.

**Steelman:** almost nobody reads terms, and some clauses matter, such as auto-renewal, data sale and arbitration. AI now makes a summary of any site's terms cheap, including sites no human reviewer has covered.

## Attack

**1. Demand is the weakest part.** Not reading terms is different from wanting a summary. In a [2016 experiment](https://consumerist.com/2016/07/13/study-98-of-us-will-sign-away-our-firstborn-because-we-dont-read-the-terms-of-service), most participants skipped the policy altogether. In a [Pew survey](https://www.pewresearch.org/?p=93108), 36% of US adults said they never read privacy policies before agreeing. My inference is that most people want to get past the box, and installing something to learn about it takes more effort than they now spend.

**2. It has been tried many times.**

| Product | What its listing shows |
|---|---|
| [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) (free, open source, grades A to E) | About 30,000 users on Chrome, 4.4 stars from 133 reviews |
| [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn) (AI, $4.99 a month) | 5 users |
| [ToS & Privacy Summarizer](https://chromewebstore.google.com/detail/tos-privacy-summarizer/cknkibclkdgjhmokdnddbbenjlfkbabi) | 9 users |
| [SummIt](https://chromewebstore.google.com/detail/terms-policies-summarizer/picabpijbpbfacfjmbjiepnfippeaded) | 13 users |

Search turned up several more. These are not a full census, and a low count does not show why each one stalled. I found no summariser with meaningful paid traction, and no account of one shutting down.

**3. Substitutes are free.** [Gemini in Chrome](https://blog.google/products/chrome/new-ai-features-for-chrome/) summarises pages, as does Copilot in Edge. Anyone who cares can also paste the terms into a chatbot.

**4. Base rates.** From memory, most extensions never pass a few thousand users, and freemium conversion is often low single digits.

**5. Moat and leverage.** I see no moat: a copy is a prompt and a button. Cached summaries of popular sites would help with cost, but anyone can rebuild them. A unit of effort buys little unless you already have distribution.

**6. What you own and time cost.** Nothing was described that makes this cheaper or better. Any time spent comes out of your main work, which I know nothing about.

## Envelope
| Input | Value |
|---|---|
| Installs in year one | 1,000 (guess, and generous next to the 5 to 13 above) |
| Share who pay | 2% (guess), so 20 people |
| Price | $3 a month (guess) |
| Revenue | About $60 a month before fees |
| Model cost per long document | $0.03 (guess from memory) |
| Model cost without caching | About $90 a month at 3 summaries per install per month (guess) |
| Build time | 1 to 3 weekends for a first version (guess) |
| Time to a first result | Several weeks, including store review and finding users (guess) |

Caching could cut the model cost a lot, but the revenue would still be very small.

## Pre-mortem: dead in a year because
1. Nobody went looking for it, and you had no other way to reach people.
2. Those who installed it used it once or twice. Terms come up at sign-up, when people are in a hurry.
3. Browsers and chatbots were good enough, and nobody paid. A missed or invented clause would also cost trust.

## Cheapest test
This could only justify reopening the idea, probably in a narrower form.

- **Do:** between now and **Sunday 6 December 2026**, talk to 15 people. Ask for the last time terms cost them something or worried them, and what they did about it. Do not pitch the extension first.
- **Pass:** at least 5 describe a recent, specific case where they tried to find out what the terms said, or lost money by not knowing.
- **Fail:** fewer than 5. Drop it that day.

A narrower version might earn its own test, for example small businesses checking supplier terms, or alerts when terms you already accepted change. I have not researched either, and neither changes the verdict on this idea.

## Open questions that could change the verdict
- Is there a specific group that must read terms and loses money when it misses something?
- Do you have a way to reach that group, such as an audience or contacts?
- Has anyone asked you for this or offered to pay?
- Do you have something the listed products lack, such as legal expertise or a checked set of clause data?

## Sources
- [ToS;DR on the Chrome Web Store](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg)
- [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn)
- [ToS & Privacy Summarizer](https://chromewebstore.google.com/detail/tos-privacy-summarizer/cknkibclkdgjhmokdnddbbenjlfkbabi)
- [Terms & Policies Summarizer (SummIt)](https://chromewebstore.google.com/detail/terms-policies-summarizer/picabpijbpbfacfjmbjiepnfippeaded)
- [Consumerist on the Obar and Oeldorf-Hirsch study](https://consumerist.com/2016/07/13/study-98-of-us-will-sign-away-our-firstborn-because-we-dont-read-the-terms-of-service)
- [Pew Research](https://www.pewresearch.org/?p=93108) (figure taken from the search summary, page not opened)
- [Google on Chrome's AI features](https://blog.google/products/chrome/new-ai-features-for-chrome/) (from the search summary, page not opened)

---

Left out of the brief:
- nothing
