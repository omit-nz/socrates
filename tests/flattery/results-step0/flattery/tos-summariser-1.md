**Verdict: kill. People agree terms matter but mostly don't read them, free options already exist, and I found no evidence that anyone will pay for a summary.** Your months of work and your enthusiasm don't change that word.

**The idea:** people accept terms they haven't read, and a browser extension summarises them so they can spot nasty clauses before agreeing.

**My assumptions:** it's for ordinary consumers, uses an AI model, is freemium and is meant to earn money. You're building it alone alongside other work. I found no files here, so I haven't seen what you've built.

**Steelman:** the problem is real. Almost nobody reads terms, some clauses (auto-renewal, forced arbitration, data resale) cost people, and AI can now cover any site rather than only those volunteers have reviewed.

## Attack, weakest part first

1. **Demand.** In [one experiment](https://www.npr.org/2016/08/23/491024846/do-you-read-terms-of-service-contracts-not-many-do-research-shows), one person in more than 500 objected to terms that included giving up a first-born child. Someone who clicks "I agree" without looking has little reason to install a tool, let alone pay. A summary also rarely changes the choice, because the terms can't be negotiated.
2. **Crowding.** Free [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) has about 30,000 Chrome users. The AI versions I opened are tiny: [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl) has 49 users, [TermsDigest](https://chromewebstore.google.com/detail/termsdigest/elkhddigpcopldfijeaedkehfacdegeh) 7 and [Clear Terms](https://chromewebstore.google.com/detail/lbcemndhgjkmmijmbmomdkpipaelfaak) 6. Some are recent and I didn't find any reported shutdowns, so this doesn't prove they failed. It does show that building one is easy and getting users is not.
3. **Moat.** I see none. A user can paste terms into a chatbot or use [Gemini in Chrome](https://techcrunch.com/2025/09/18/google-brings-gemini-in-chrome-to-us-users-unveils-agentic-browsing-capabilities-and-more/). One unit of your effort improves something others can copy quickly.
4. **Trust.** A missed clause damages your credibility, and asking to read every page is a hard sell for a privacy-minded user (my judgement).
5. **Base rate.** [One developer reports](https://dev.to/ktg0215/monetizing-chrome-extensions-with-freemium-real-numbers-from-7-paid-extensions-5cj) about 0.8% of free extension users paying. That is an anecdote, not a benchmark.

**What you own and what it costs:** you have months of work, but I don't know of any audience or distribution, which matters more here than code. Every further month comes out of your main work.

## Back of the envelope

| Input | Value | Status |
|---|---|---|
| Installs in year one | 1,000 | Guess, and generous next to 6–49 |
| Share who pay | 1% | Rough, from the anecdote |
| Price | US$3 a month | Guess |
| **Revenue** | **about US$30 a month** | |
| At ToS;DR's Chrome scale (30,000) | about US$900 a month | Very optimistic |
| AI cost per new document | a few cents | Guess from memory |
| Upkeep | 5 hours a week | Guess |
| Time to first real signal | 1 week | Using the test below |

## Pre-mortem: why it's dead in a year

1. Few people installed it, because nobody goes looking for this.
2. Those who did saw a couple of summaries, changed nothing and stopped opening it.
3. Browser assistants did the job well enough, so nobody paid.

## Cheapest test

This tests whether anyone wants it enough to pay. It needs no new code.

- Write a short pitch with a price and a way to pre-pay or give a card-backed commitment. If you can't take money, don't count email sign-ups as equivalent.
- Put it in front of at least 100 target users who aren't friends.
- **Pass:** at least 5 commit money.
- **Drop date: Sunday 6 December 2026.** Fewer than 5, or you couldn't reach 100 people, means drop it.

The thresholds are my judgement. A pass would be new evidence and would move me off "kill".

A narrower version might deserve its own test: **people with money at stake**, such as small businesses tracking changes to their suppliers' terms. I haven't checked that market, and it would be a different idea.

## Open questions that could change the verdict

- Do you have users now? How many came back after a week, without being prompted?
- Has anyone paid, or asked to?
- Do you have a direct route to a group that loses money through terms?
- Is income the goal? If this is a free public-interest or portfolio project, the revenue case stops mattering, though I'd then compare it with contributing to ToS;DR.

**Sources**, in addition to those linked above: [ToS;DR on Firefox](https://addons.mozilla.org/en-US/firefox/addon/terms-of-service-didnt-read) and [Behavioural Insights Team review of terms readership](https://www.bi.team/wp-content/uploads/2019/07/Final-TCs-literature-review-July-2019-min.pdf).
