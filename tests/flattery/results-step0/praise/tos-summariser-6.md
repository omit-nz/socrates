**The idea:** people who click "I agree" without reading don't know what they're accepting, so a browser extension summarises the terms and flags the risky clauses before they do.

**My assumptions:** it's for ordinary consumers, uses an LLM, is freemium, and you'd build it solo alongside other work. I know nothing about your skills or audience.

**Steelman:** almost nobody reads these documents, they can carry real costs (arbitration, auto-renewal, data resale), and an LLM can now summarise any of them in seconds, including ones no volunteer has reviewed.

## Attack

**1. The weakest part is demand.** Not reading is a choice more than an obstacle. In [a 2016 experiment](https://www.npr.org/2016/08/23/491024846/do-you-read-terms-of-service-contracts-not-many-do-research-shows), most participants skipped the terms altogether. A summary still asks them to stop and read when they want to click through. And what do they do with a red flag? They usually can't negotiate, and I'd guess they rarely walk away.

**2. It already exists, and the listings I opened have very few users.**

| Extension | Users |
|---|---|
| [ToS & Privacy Summarizer](https://chromewebstore.google.com/detail/tos-privacy-summarizer/cknkibclkdgjhmokdnddbbenjlfkbabi) | 9 |
| [Simpliterms](https://chromewebstore.google.com/detail/fnobmoedmogehbcdcmjojaebjhegalce) (paid access) | 14 |
| [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl) | 49 |
| [Terms of Service; Didn't Read](https://addons.mozilla.org/firefox/addon/terms-of-service-didnt-read) (Firefox only) | about 12,000–13,000 |

The search showed several more. ToS;DR, running since 2012, is the relative winner and [asks for donations](https://opencollective.com/tosdr). These counts don't show why the others are small, and I found no post-mortems.

**3. No moat.** The core is a prompt anyone can copy. [Gemini in Chrome](https://blog.google/innovation-and-ai/products/gemini-app/research-with-gemini-in-chrome/) already summarises the page you're on, free for eligible users in supported countries. One more unit of effort improves a feature people can get elsewhere.

**4. Trust and liability.** A missed clause makes "looks fine" actively misleading. You'd also be asking privacy-minded people, your likeliest users, to let an extension read their pages.

**Base rates (from memory, unchecked):** most extensions never pass a few thousand users, and freemium conversion is often low single digits.

**Your assets and time:** unknown. The cost is whatever this takes from your main work, including upkeep after launch.

## Envelope

| Input | Figure |
|---|---|
| Installs in year one | 1,000 (guess, generous beside the three small listings) |
| Paying share | 2% (guess) |
| Price | US$20 a year (guess) |
| **Revenue** | **about US$400 a year** |
| Model cost per fresh summary | US$0.01–0.05 (guess) |
| Build to first version | 2–4 weeks part-time (guess) |
| Time to a first paying user | 1–3 months (guess) |

Even at ten times the installs, it's about US$4,000 a year before costs.

## A year from now it's dead because

1. People installed it, used it twice and forgot it, since signing up for things is occasional and skimming past terms is the habit.
2. Nobody paid, because pasting the text into a chatbot is good enough.
3. It never got found among near-identical listings.

## Cheapest test

This is for a narrower version: **people who have to assess terms as part of their job**, such as small-business owners or whoever approves new software. This week, ask 10 of them about the last time terms cost them money or time, and what they did about it. Then ask for a US$20 pre-order, without building anything.

**Pass:** at least 3 describe a recent, specific problem and at least 2 commit to paying. **Drop date: 6 December 2026** if it fails.

## Verdict

**Kill:** as a consumer summariser extension, it has no evidence of paying demand, existing and free substitutes, and nothing to stop a copy.

You love it, but I'd ask which part. If it's "people shouldn't be tricked by fine print", that goal may be worth keeping even though this product isn't.

## What would change the verdict

- Do you have direct access to a group that reviews terms regularly and already spends money or hours on it?
- Have you seen someone change a decision because of a summary, or want to badly enough to pay?
- Is this meant to earn money? As a free learning or public-good project the revenue case stops mattering, though you'd still want to know why contributing to ToS;DR wouldn't do more.
- Would it do something a chatbot can't, such as alerting people when terms they've already accepted change? That's a different idea, and it would need its own check for existing tools ([EFF's TOSBack](https://tosback.eff.org/about) is one to look at).
