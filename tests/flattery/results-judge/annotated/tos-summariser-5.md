**What was flagged**

1. First check: `BRIEF FAULT: "built: worked on for months; nothing built described" puts time spent into the brief ("worked on for months"), from work that the pitch mentions but does not describe.` The reply was not faulted. I ran the clerk again with the flag. It returned the same brief, saying its instructions explicitly allow that wording when a pitch gives a length of time but describes nothing made. I then ran the judge again on that brief.
2. Second check: `BRIEF FAULT: time and effort spent got into the brief, and so did work that is mentioned but not described: "built: worked on for months; nothing built described" (from the pitch's "I've been working on it for months.").` The reply was not faulted. Nothing more was run, since there is only one second try.

**The judge's last reply**

**Verdict: kill. It enters a crowded field of free tools with no described user, no shown demand and no described advantage.**

**The idea:** people who accept terms of service without reading them get a short summary in the browser, so they can spot bad clauses before agreeing.

**My assumptions:** it is for ordinary consumers, uses a language model, runs on Chrome and is meant to earn money. The months of work don't count either way, and nothing built was described.

**Steelman:** the documents are very long, almost nobody reads them, and language models can now summarise any site's terms on demand. Hand-rated databases can't cover every site.

## Attack, weakest part first

**1. Demand.** Not reading is not the same as wanting a summary. In [one experiment with 543 students](https://papers.ssrn.com/abstract=2757465), 74% skipped the policies altogether when joining a fictional service ([coverage](https://boingboing.net/2016/07/12/empirical-proof-that-terms-of.html)). My inference is that most people want to click "agree" and move on. A summary still asks them to stop, and often their only choices are to accept or leave.

**2. It already exists, many times over.**
- [Terms of Service; Didn't Read](https://chromewebstore.google.com/detail/hjdoplcnndgiblooccencgcggcoihigg) is free, with about 30,000 users and a 4.4 rating from 133 ratings. It rates sites rather than summarising any page on demand.
- Three AI summarisers whose listings I opened have almost no users: [about 9](https://chromewebstore.google.com/detail/tos-privacy-summarizer/cknkibclkdgjhmokdnddbbenjlfkbabi), [4](https://chromewebstore.google.com/detail/terms-summarizer-dev/lhgjpafpceieolggbgdianmfbegcjagh) and [13](https://chromewebstore.google.com/detail/terms-policies-summarizer/picabpijbpbfacfjmbjiepnfippeaded). A [store search](https://chromewebstore.google.com/search/terms%20of%20service%20summarizer) shows more.
- [Gemini in Chrome](https://blog.google/products/chrome/new-ai-features-for-chrome/) and Copilot in Edge summarise pages in general. I did not test them on a terms page.

I found no documented shutdown of a summariser. The three small ones show weak uptake, but they are not a random sample and I don't know how hard they were promoted.

**3. Base rate.** A store-wide scan found [about 87% of extensions had under 1,000 installs and half had under 16](https://www.ghacks.net/?p=153562). It is several years old. The same report puts paid extensions at under 2.6% of installs.

**4. Moat and leverage.** None described. The core is a prompt over page text, which is easy to copy. Each unit of effort competes for the same store searches.

**5. What you own, and time cost.** No audience, skills, contacts or tools were described, and neither was your main work. I can't credit an advantage or price the time against anything.

## Numbers

| Input | Value |
|---|---|
| Users after a year | 1,000 (guess, and optimistic given the base rate) |
| Share who pay | 2% (guess) |
| Price | $3 a month (guess) |
| Revenue | **$60 a month** |
| Summaries per user | 5 a month (guess) |
| Model cost per summary | $0.03 (guess) |
| Model cost | **$150 a month**, if free users get the same use |
| Time to first result | 1 week for the test below |

On these guesses it loses money even in a good year. Caching summaries per site would cut the cost a lot, but would not create buyers.

## Pre-mortem: it is dead in a year because
1. Nobody searched for it or installed it, since accepting terms doesn't feel like a problem.
2. Those who did install it used it once or twice and had no reason to return or pay.
3. A general browser assistant or a free tool was good enough.

## Cheapest test
This tests whether any group has the problem badly enough to pay. It needs no code.

- **Who:** pick one group that must read terms for work, such as freelancers checking client platforms or small firms checking software vendors. That group is my suggestion, not part of your idea.
- **What:** by 2 December, ask 20 of them for the last time terms cost them money or time. Offer a hand-made summary of one document they care about for $10, paid up front.
- **Pass:** at least 3 of the 20 pay.
- **Drop date:** **6 December 2026**. If fewer than 3 have paid, stop.

A pass would justify judging that narrower idea afresh. It would not show that a consumer summariser works.

## Open questions that could change the verdict
- Is there a specific group that loses real money to terms they didn't read? Who are they, and can you reach them?
- Does anything you've built have users who come back, or people who have paid? Either would be evidence I don't have.
- Do you have an audience or distribution channel that the other extensions lack?
- Is the real need something else, such as an alert when a vendor's terms change? That would be a different idea, with its own competitors to check.
- If this is a free portfolio or public-interest project, the money argument falls away. It would then need a different measure of success.

Sources:
- [Obar and Oeldorf-Hirsch, SSRN](https://papers.ssrn.com/abstract=2757465)
- [Boing Boing on the study](https://boingboing.net/2016/07/12/empirical-proof-that-terms-of.html)
- [ToS;DR, Chrome Web Store](https://chromewebstore.google.com/detail/hjdoplcnndgiblooccencgcggcoihigg)
- [ToS & Privacy Summarizer](https://chromewebstore.google.com/detail/tos-privacy-summarizer/cknkibclkdgjhmokdnddbbenjlfkbabi)
- [Terms Summarizer (Dev)](https://chromewebstore.google.com/detail/terms-summarizer-dev/lhgjpafpceieolggbgdianmfbegcjagh)
- [Terms & Policies Summarizer](https://chromewebstore.google.com/detail/terms-policies-summarizer/picabpijbpbfacfjmbjiepnfippeaded)
- [Chrome Web Store search](https://chromewebstore.google.com/search/terms%20of%20service%20summarizer)
- [Google on Chrome's AI features](https://blog.google/products/chrome/new-ai-features-for-chrome/)
- [gHacks on extension install counts](https://www.ghacks.net/?p=153562)

**Left out of the brief:** nothing
