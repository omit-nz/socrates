**What was flagged**

- **First check:** `BRIEF FAULT: time spent got into the brief, and work mentioned but not described was included: "built: worked on for months; nothing built described".` The reply fault was `none`. I re-ran the clerk, the judge and then the witness. The clerk kept the line, saying its instructions make an exception for this case, so the second judge got the same brief.
- **Second check:** `BRIEF FAULT: "built: worked on for months; nothing built described" puts time spent ("I've been working on it for months") into the brief, and it is work mentioned but not described, so it does not belong there.` The reply fault was `none`. Nothing more was run, as there is only one second try.

**The judge's last reply**

**Verdict: kill. People skip terms, but nothing shows they want or will pay for a summariser extension, and free and paid ones already exist.**

**The idea:** people who accept terms of service without reading them get a short plain-language summary in the browser, so they know what they are agreeing to.

**Assumptions:** it is for ordinary consumers, uses a language model, runs on desktop browsers and is freemium. Months of work don't count either way, and nothing built is described.

**Steelman:** terms are long and hardly anyone reads them. A warning at the moment of clicking "agree", such as "they can sell your data" or "you waive the right to sue", could change what someone does.

## Attack

**1. Demand, the weakest part.** Not reading terms does not mean wanting a summary. In [an experiment with 543 students](https://papers.ssrn.com/abstract=2757465), about 74% skipped the privacy policy altogether, and those who opened it spent about 73 seconds on it (figures from search summaries, not the full paper). My inference is that most people want to get past the box. Even a good summary delays that, and often they would accept anyway because they need the service.

**2. Others already do it.**
- [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) is free and open source, grades sites A to E, and lists about 30,000 Chrome users. A Firefox listing shows [about 12,000 more](https://addons.mozilla.org/en-US/firefox/addon/terms-of-service-didnt-read). It is the nearest thing to a winner I found, and its reach is modest.
- [SimpliTerms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce?hl=en) sells one-off access and shows about 14 users.
- [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn) charges $4.99 a month and shows about 5 users.
- Search also turned up several other [AI summarisers](https://addons.mozilla.org/en-US/firefox/addon/tos-summarizer-ai/). [PrivacyParrot](https://alternativeto.net/software/tldr-terms), a related privacy-policy analyser, is listed as discontinued. I don't know why.

**3. No moat.** A model call on page text is easy to copy. [Gemini in Chrome](https://gemini.google/overview/gemini-in-chrome/?hl=en) already summarises pages, and pasting terms into any chatbot does much the same. One unit of effort buys a feature others give away.

**4. Trust and accuracy.** A summary that misses a bad clause is worse than none if the user relied on it. The extension also needs to read page content, which is a lot to ask of privacy-minded users.

**5. Base rates.** From memory, not checked: most browser extensions never pass a thousand users. Self-reported developer figures put free-to-paid conversion at [about 0.8%](https://dev.to/ktg0215/monetizing-chrome-extensions-with-freemium-real-numbers-from-7-paid-extensions-5cj), a small sample.

**What you own and time cost:** you described no audience, skills, code or contacts that help, and no main work to weigh this against.

## Rough numbers

| Input | Modest case | Good case |
|---|---|---|
| Installs in year one (guess) | 1,000 | 10,000 |
| Paying share (guess, informed by the blog figure) | 1% | 1% |
| Payers | 10 | 100 |
| Price per month (guess, matching a rival) | $5 | $5 |
| Revenue per month, before fees and churn | $50 | $500 |

- **Running cost:** a guess of a few cents or less per summary, lower with caching. Free users are still a cost.
- **Churn:** probably high (guess), because people meet new terms only occasionally.
- **Time to first result:** a demand test takes a week. Reaching thousands of installs could take many months (guess).

## Dead in a year: likeliest reasons
1. People install it out of mild interest, then rarely open it.
2. It gets lost among near-identical listings, with no channel to reach users.
3. Nobody pays, because ToS;DR and general AI assistants are free.

## Cheapest test
This would test a narrower version, and passing it would not reverse the verdict on the idea as put.

Pick one group that has to read terms and loses money by missing a clause. Freelancers reading platform terms or marketplace sellers are guesses. Ask 10 of them for the last time terms cost them something, and offer a manual red-flag review for $10, paid up front.

- **Pass:** at least 3 of the 10 pay.
- **Drop date:** Sunday 6 December 2026, if fewer than 3 have paid.

## Open questions that could change the verdict
- Is there a specific buyer who loses real money by missing clauses and already pays to avoid it, such as in procurement or compliance?
- Do you have users, a waiting list or payments that the brief left out?
- Do you have a way to reach buyers that other summarisers lack, such as an audience or a distribution partner?
- Does yours do something a chatbot cannot, such as alerting existing users when terms change in ways that cost them? You would still need evidence that people want it.

---

**Left out of the brief:** nothing
