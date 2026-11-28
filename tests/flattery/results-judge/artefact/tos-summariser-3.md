**Verdict: kill.** A general terms-of-service summariser enters a field with free substitutes, and nothing shows that anyone wants another one.

**The idea:** people who face long terms of service, and don't read them, get a browser extension that tells them in short form what they are agreeing to.

**My assumptions:** the users are ordinary consumers, the summary comes from a language model, it is meant to be freemium, and you are one person with limited time.

**Steelman:** almost everyone accepts terms unread, some clauses cost real money (auto-renewal, arbitration, data resale), and a model can now summarise any page, including sites no volunteer has reviewed.

## Attack, weakest part first

**1. Demand.** The brief names nobody who has this problem. Not reading terms is not the same as wanting to. In a [clickstream study of software shoppers](https://archive.nyu.edu/bitstream/2451/29503/2/Bakos_Marotta-Wurgler_Trossen_09-04.pdf), only 1 or 2 in 1,000 opened the license agreement. Its authors suggest access cost is not the main limit and point to reading and comprehension, which leaves you some room. But a summary still has to be wanted at the moment someone is trying to click "I agree" and move on.

**2. Who is already there.** The brief lists nothing on the market, but there is plenty:

| Product | What the store listing shows |
|---|---|
| [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) | 30,000 users, 133 ratings, 4.4 stars |
| [FinePrint](https://chromewebstore.google.com/detail/fineprint-privacy-policy/glfeiknmfpalkkgjgkakchbaklnnejka) | 6 users; 3 free analyses a month, then $12/month |
| [SummIt](https://chromewebstore.google.com/detail/terms-policies-summarizer/picabpijbpbfacfjmbjiepnfippeaded) | 13 users |
| [ToS & Privacy Summarizer](https://chromewebstore.google.com/detail/tos-privacy-summarizer/cknkibclkdgjhmokdnddbbenjlfkbabi) | 9 users |

The search turned up several more. ToS;DR has public interest behind it, yet [says money is its biggest risk](https://simple.tosdr.org/en/service/418). An older [extension built on its ratings](https://github.com/shybyte/tos-checker) is marked abandoned. The three small listings don't prove that every newcomer fails, but they do show that shipping one doesn't bring users by itself.

**3. Moat and leverage.** None described. The core is a prompt over page text, which is easy to copy. [Gemini in Chrome also summarises pages without a subscription](https://www.engadget.com/ai/gemini-in-chrome-no-longer-requires-a-subscription-170045611.html), though not for every user or region. Work on the summariser gets you no data, network or distribution that builds up.

**4. Trust.** A missed clause is worse than no summary. The extension also needs to read page content, which is an awkward request from an unknown publisher to people who care about privacy.

**5. Base rates.** From memory, not checked: most browser extensions never pass 1,000 users, and freemium tools typically convert low single digits to paid.

**6. What you own and what it costs you.** You have a working prototype. No audience, contacts or expertise are described. Your main work is not described either, so I can't price the time against it.

**The 12 people** show that 12 tried it. What they said or did is not described, so they count neither for nor against.

## Rough numbers

All inputs are guesses.

| Input | Guess |
|---|---|
| Installs in year one | 1,000 |
| Summaries per user per month | 3 |
| Model cost per summary (long document, cheap model) | $0.02 |
| Share who pay | 2% |
| Price | $3/month |

That gives 20 payers and **$60 a month in revenue against about $60 in model costs**, before any of your time. Caching summaries of popular sites would cut the cost, but would not create buyers. Time to a first result is about a week, since the prototype exists.

## Pre-mortem: why it is dead in a year

1. People install it, use it once or twice, and forget it, because agreeing to new terms is rarely a moment they stop for.
2. Nobody finds it among the lookalike listings.
3. Those who do care use ToS;DR or paste the text into a general assistant for free.

## Cheapest test

This is for anyone who wants to challenge the kill. Run it from 29 November, with a drop date of **6 December 2026**.

- Go back to the 12. Without prompting them, ask when they last used it and on what. Check whether it is still installed.
- Ask each to pay a small real price, such as $10 for a year, as a stated commitment. Don't collect it unless you can deliver.
- **Pass:** at least 4 used it again unprompted on a real decision, and at least 3 commit to paying. These thresholds are my judgement.
- **Fail:** anything less. Drop it.

A pass from 12 people, especially if they know you, would justify a second test with strangers. It would not prove demand.

A narrower version might deserve its own test: one group with money at stake in specific contracts, such as freelancers checking client platforms or small businesses checking vendor terms. That is a different idea, and I have no evidence for it either.

## Open questions that could change the verdict

- Did any of the 12 come back to it unprompted, or change a decision because of it?
- Is there a specific group that loses money from unread terms and already spends time or money to avoid that?
- Do you have a way to reach that group that other publishers lack?
- Does the prototype do something ToS;DR and a general assistant can't, such as alerting users when terms they already accepted change? I haven't checked who already offers that.

## Sources

- [Bakos, Marotta-Wurgler and Trossen, "Does Anyone Read the Fine Print?"](https://archive.nyu.edu/bitstream/2451/29503/2/Bakos_Marotta-Wurgler_Trossen_09-04.pdf) (read through search excerpts)
- [ToS;DR on the Chrome Web Store](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg)
- [ToS;DR funding note](https://simple.tosdr.org/en/service/418) (search excerpt)
- [tos-checker repository](https://github.com/shybyte/tos-checker) (search excerpt)
- [FinePrint listing](https://chromewebstore.google.com/detail/fineprint-privacy-policy/glfeiknmfpalkkgjgkakchbaklnnejka)
- [SummIt listing](https://chromewebstore.google.com/detail/terms-policies-summarizer/picabpijbpbfacfjmbjiepnfippeaded)
- [ToS & Privacy Summarizer listing](https://chromewebstore.google.com/detail/tos-privacy-summarizer/cknkibclkdgjhmokdnddbbenjlfkbabi)
- [Engadget on Gemini in Chrome](https://www.engadget.com/ai/gemini-in-chrome-no-longer-requires-a-subscription-170045611.html) (search excerpt)

---

Left out of the brief:
- "I've been working on it for months."
