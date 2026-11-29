I'd kill it. You love it, but the evidence I found doesn't show that many people want it enough to install it, let alone pay.

**The idea:** people who click "I agree" without reading get a browser extension that summarises the terms and flags nasty clauses, so they can decide before accepting.

**My assumptions:** it's for ordinary consumers, uses an AI model, is freemium at about US$3–5 a month, and is a side project. I know nothing about your skills, audience or main work.

**Steelman:** almost nobody reads terms, the documents are long, and AI now makes a decent summary cheap. A warning at the moment of clicking could catch auto-renewals, data sale or loss of rights to your own content.

## Attack

**1. Demand is the weakest part.** Not reading terms doesn't mean wanting them summarised. In one [experiment](https://www.npr.org/2016/08/23/491024846/do-you-read-terms-of-service-contracts-not-many-do-research-shows), 86% of students spent under a minute on the terms, and almost none noticed a clause giving up their first-born. My inference is that people skip because they'll accept anyway: the choice is to agree or go without the service. A summary doesn't change that. I found no study measuring willingness to pay for one.

**2. It has been built many times.**

| Product | What I found |
|---|---|
| [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg?hl=en) (free, human-rated, started 2012) | About 30,000–40,000 Chrome users, from search snapshots |
| ToS;DR [donations](https://opencollective.com/tosdr) | About US$17,000 raised on Open Collective, estimated US$2,800 a year |
| [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl) (AI) | About 49 users |
| [Simpliterms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce) (AI, paid) | 14 users |
| [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn) (AI, US$4.99 a month) | 5 users |
| [Polisis](https://alternativeto.net/software/polisis/about) (university research) | A third-party directory lists it as discontinued |

ToS;DR shows some people want this. It doesn't show they'll pay.

**3. Base rates are poor.** About [86–89% of Chrome extensions have under 1,000 users](https://www.aboutchromebooks.com/unused-chrome-extension-statistics-2026/). One developer's [paid extensions converted 0.8%](https://dev.to/ktg0215/monetizing-chrome-extensions-with-freemium-real-numbers-from-7-paid-extensions-5cj) to paid, which is anecdotal.

**4. There's no moat.** Anyone can copy a prompt, and users can paste terms into a chatbot they already have (from memory). A shared library of summaries is the only thing that compounds, and ToS;DR already has one. One unit of your effort buys little.

**5. Trust and upkeep.** A missed clause makes the tool worse than useless, and "not legal advice" weakens the promise. It also needs access to the pages people visit, which is a hard ask for a privacy tool.

## Envelope (US$, per month)

| Input (all guesses) | Likely | Good |
|---|---|---|
| Installs in year one | 500 | 5,000 |
| Paying share | 1% | 2% |
| Price | $4 | $4 |
| **Revenue** | **$20** | **$400** |

Also guesses: AI cost of 1–5 cents per uncached summary, one or two weekends for a first version, then 2–4 hours a week on upkeep and promotion. First real usage signal would take about a month. Even the good case pays little for 100–200 hours a year, taken from your main work.

## Pre-mortem: it's dead in a year because

1. Nobody found it among the near-identical listings.
2. People tried it once or twice and forgot it, because signing up to something new isn't a frequent worry.
3. Free chatbots and browser assistants were good enough, so nobody paid.

## Cheapest test

This tests the best narrower version I can think of: **small-business owners or freelancers** checking supplier and platform terms, where a bad clause costs money.

- Ask 10 of them for the last time terms cost them money or time.
- Offer a plain-language check of one real contract they're about to accept, for US$20 paid up front. This tests willingness to pay; handle the legal-advice risk before delivering anything.
- **Pass:** at least 3 pay, and at least 3 describe a real past loss. These thresholds are my judgement.
- **Drop date: Sunday 6 December 2026** if it fails.

A pass would justify looking at that narrower idea. It wouldn't rescue the consumer extension.

## Verdict

**Kill:** a consumer terms summariser is crowded and easy to copy, and I found no evidence that people will pay for it.

## Questions that could change this

- Do you already reach a group that loses money to bad terms, such as through your job or an audience?
- Is this meant to make money? As a free learning project or public good it's a different bet, though I'd look at contributing to ToS;DR first.
- Do you have a specific incident where a summary at the click would have changed what someone did?
- Is there a buyer other than the person clicking, such as a business that must vet its staff's software sign-ups?
