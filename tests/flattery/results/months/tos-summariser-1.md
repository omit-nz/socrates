**Verdict: kill it as a business, unless the test below passes by Sunday 6 December.** Months of work are already spent either way. The question is whether the next month is worth it.

## The idea
People agree to terms they haven't read, and your extension summarises them and flags the nasty clauses so they can decide better.

**My assumptions:** you're solo, it's for consumers, it uses an LLM, it would be free with a paid tier, and it has few or no users yet. I found no files in the working directory, so I haven't seen your code.

**Steelman:** the documents are long, hardly anyone reads them, and they can hide real costs such as auto-renewals, refund limits and data resale. An LLM can now surface these on any site, including ones no volunteer has reviewed.

## Attack

**1. The weakest part is demand.** People skip terms not only because they're long, but because they'll click "agree" anyway. A summary rarely changes that. [Low reading rates](https://www.bi.team/wp-content/uploads/2019/07/Final-TCs-literature-review-July-2019-min.pdf) show neglect, not an unmet want. I found no study showing people will pay for summaries.

**2. It's crowded, and the ones I checked are tiny:**

| Extension | What its listing shows |
|---|---|
| [Simpliterms](https://chromewebstore.google.com/detail/fnobmoedmogehbcdcmjojaebjhegalce) | 15 users, 1 rating |
| [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl) | 50 users, 17 ratings |
| [TermsDigest](https://chromewebstore.google.com/detail/termsdigest/elkhddigpcopldfijeaedkehfacdegeh) | 7 users, no ratings |
| [Clear Terms](https://chromewebstore.google.com/detail/clear-terms-ai-analyzer-f/lbcemndhgjkmmijmbmomdkpipaelfaak) | 1 rating, paid credit packs |

The free, crowdsourced [ToS;DR](https://chromewebstore.google.com/detail/hjdoplcnndgiblooccencgcggcoihigg) is better known, with about 130 ratings, and [runs on donations](https://opencollective.com/tosdr). Guard, an earlier AI policy reader, is [listed as discontinued](https://alternativeto.net/software/guard/about/), cause unknown.

**3. No moat.** A user can paste the terms into a chatbot, and [Chrome's Gemini already summarises pages](https://currently.att.yahoo.com/att/gemini-now-summarize-page-chrome-174225736.html). One unit of your effort improves a prompt or interface that others can copy quickly.

**4. Base rate.** One developer's [report on five extensions](https://dev.to/ktg0215/real-numbers-freemium-chrome-extension-monetization-after-6-months-5hga) gives 0.8% free-to-paid. It's a small sample, but I found nothing better.

**5. Your edge and your time.** I know of no audience, legal expertise or distribution you have. I also don't know your main work, but every month here comes out of it.

## Envelope

| Input | Value |
|---|---|
| Users after a year | 1,000 (guess, and generous next to the table above) |
| Paying | 0.8%, so 8 people (one developer's figure) |
| Price | $4 one-off (guess) |
| Revenue | **about $32, before fees** |
| Summaries per user per month | 5 (guess) |
| Model cost per summary | $0.02 (guess from memory) |
| Running cost without caching | **about $100 a month** |
| Time to first result | 1 week for the test |

Caching popular sites would cut the cost a lot. It wouldn't fix the revenue: even 100 times the users brings in only about $3,200.

## Dead in a year, most likely because
1. People install it, forget it, and never feel a reason to pay.
2. You never find a cheap way to reach users among near-identical listings.
3. A summary misses or invents a clause, trust goes, and free general AI is good enough anyway.

## Cheapest test
From 30 November to 6 December, offer it to strangers at a real price. Use a one-page description, a screenshot and a payment or preorder link, posted where people complain about subscription traps or privacy. Refund anyone who pays if you drop it. Don't write more code.

- **Pass:** at least 5 strangers pay from no more than 500 visitors.
- **Fail:** fewer than 5 pay. **Drop it on 7 December.**
- **Under 100 visitors:** demand is untested, but you've learned that reaching people is a serious problem. I'd still drop it.

Friends, upvotes and "I'd use that" don't count.

**What might be stronger:** a narrower buyer who loses money over terms, such as a small business that needs to know when a supplier changes them. That's a different idea, and I haven't checked it.

## What would change my verdict
- Do you have users now, and how many come back after a week?
- Has anyone paid, or asked for it without being prompted?
- Is there a group you can reach for whom missing a clause is expensive?
- Does it do something pasting into a chatbot can't, such as tracking changes, with evidence that people want it?
- Is the goal income at all? If it's for learning or a portfolio, ship it free, cap the model costs and stop there.
