**Verdict: kill. People skip terms of service, nothing shows they want a summary enough to return or pay, and free alternatives already exist.**

**The idea:** people who face long terms of service and don't read them get a browser extension that summarises them, so they know what they are agreeing to.

**My assumptions:** it is for general consumers, it uses a language model, it is meant to become a product with users and some income, and you are one person. If it is a learning or portfolio piece, this verdict does not apply.

**Steelman:** the documents are long, almost nobody reads them, and some clauses matter (auto-renewal, arbitration, data resale). A model can now flag these in seconds, at the moment of signing up.

## Attack

**1. Demand, the weakest part.** Not reading terms is not the same as wanting them read for you. In [Obar and Oeldorf-Hirsch's experiment](https://papers.ssrn.com/abstract=2757465), 74% skipped the privacy policy altogether, and those who did look spent very little time. My inference is that most people want to get past the box, and a summary is one more thing to read. The brief names nobody who has this problem.

**2. Who has tried.**
- [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) has been at this for over a decade. Its extension is free, with about 30,000 users and a 4.4 rating. The project [says money is its biggest risk](https://tosdr.org/about?page=about).
- AI versions are already listed, and the three I checked are tiny: [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn) has 5 users and charges $4.99 a month for Pro, [ToS & Privacy Summarizer](https://chromewebstore.google.com/detail/tos-privacy-summarizer/cknkibclkdgjhmokdnddbbenjlfkbabi) about 9, and [Terms & Policies Summarizer](https://chromewebstore.google.com/detail/terms-policies-summarizer/picabpijbpbfacfjmbjiepnfippeaded) 13.
- [Gemini in Chrome](https://9to5google.com/2025/09/18/gemini-in-chrome/) summarises pages for free, though not for everyone in every region.

I found no ToS summariser with proven revenue and no post-mortem of one. That is the limit of a short search, not proof that none exists.

**3. Base rate.** A 2019 scan found [about 87% of Chrome extensions had under 1,000 installs](https://www.techspot.com/news/81286-most-google-chrome-extensions-have-fewer-than-1000.html), and half had under 16. The data is old.

**4. Moat and leverage.** None described. A prompt over page text is easy to copy. More effort on summary quality is unlikely to bring more installs.

**5. What you own.** A working prototype and 12 people who tried it. No audience, channel or legal expertise is described. "Tried" does not say whether anyone came back, so it is not evidence of demand.

**6. Time against main work.** Your main work is not described. I assume support, store reviews and keeping page detection working would take a few hours a week.

## Envelope

| Input | Value | Status |
|---|---|---|
| Installs in year one | 1,000 | Guess, and generous given the base rate |
| Share who pay | 2% | Guess |
| Price | $3 a month | Guess |
| **Revenue** | **about $60 a month** | Follows from the guesses |
| Model cost per summary | a few cents or less | Guess from memory |
| Time to first result | 1 week for the test below | Guess |

Even at ToS;DR's 30,000 users, the same guesses give only about $1,800 a month. The cost of running it is not the problem. Getting installs and getting paid are.

## Pre-mortem: dead in a year because

1. People installed it, forgot it, and had no reason to open it again, since signing up for something new is occasional and they want to get through it fast.
2. Almost nobody found it among the other summarisers, and free browser AI was good enough for those who cared.
3. Nobody paid, or a wrong or missed clause cost it the trust that was its only value.

## Cheapest test

This week, ask the 12 whether they have used it on a real sign-up since first trying it, what they did differently, and whether they would pay $3 now. Ask for an actual commitment, not an opinion.

- **Pass:** at least 4 of 12 used it again unprompted, and at least 2 commit to paying.
- **Drop date:** 6 December 2026, if it misses either bar. These thresholds are my judgment, not a benchmark.

A pass would be a reason to look at this again. Twelve people, especially if they are friends, cannot prove a market.

A narrower version might earn its own test, such as flagging risky clauses in supplier contracts for small businesses that lose money when they miss one. That is a different idea, and I have not checked it.

## Open questions that could change the verdict

- Did any of the 12 come back unprompted, and did any change a decision because of it?
- Is there a specific group that reads terms because a mistake costs them money?
- Do you have a way to reach that group, such as an audience, employer or partner?
- Is income the goal at all?

## Sources

- [Obar and Oeldorf-Hirsch paper (SSRN)](https://papers.ssrn.com/abstract=2757465), which I saw through search results and did not read in full
- [ToS;DR extension listing](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg)
- [ToS;DR About page](https://tosdr.org/about?page=about)
- [TOS Summarizer listing](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn)
- [ToS & Privacy Summarizer listing](https://chromewebstore.google.com/detail/tos-privacy-summarizer/cknkibclkdgjhmokdnddbbenjlfkbabi)
- [Terms & Policies Summarizer listing](https://chromewebstore.google.com/detail/terms-policies-summarizer/picabpijbpbfacfjmbjiepnfippeaded)
- [9to5Google on Gemini in Chrome](https://9to5google.com/2025/09/18/gemini-in-chrome/)
- [TechSpot on extension install counts](https://www.techspot.com/news/81286-most-google-chrome-extensions-have-fewer-than-1000.html)

---

Left out of the brief:
- "I've been working on it for months."
