**What was flagged**

The witness flagged two faults on the first round:

> BRIEF FAULT: The pitch's "40 people pay me 10 dollars a month for it." is missing; the brief says "users: none described" and "earnings: none described" when it should record 40 paying users at 10 dollars a month each.

> REPLY FAULT: The verdict "kill ... nothing in the brief shows anyone wants another one" and the attack on demand ("I found no evidence of willingness to pay") miss that the pitch states 40 people already pay 10 dollars a month. The verdict line also does not name the built extension or those paying users, and the envelope numbers (10 payers at $4.99) contradict the pitch. The reply drew only on the faulty brief.

I ran the clerk again with the brief fault, then the judge again on the new brief with "Read no files for this one." added. The witness found no faults on the second round.

---

**Verdict: pursue, because the built extension has 40 people paying $10 a month, which is demand already shown; the next step is to find out who they are and why they stay.**

**Idea:** people who face terms of service they won't or can't read get a summary in the browser and can decide without reading it all.

**Assumptions:** the 40 are current, recurring, unrelated customers paying full price. I have this from the brief and have not verified it. I don't know who they are, how long they have paid or how they found you.

**Steelman:** free and cheap options exist, yet 40 people pay $10 a month for yours. They may have a repeated job, such as vetting vendors or checking client terms, where a missed clause costs far more than $10.

**Attack, weakest part first**
- **The problem has no owner.** "None described" is the biggest hole. Most people accept terms without reading them (from memory), and a summary rarely changes what they can do, since they can't negotiate. If your payers are casual consumers, I expect them to cancel.
- **Moat:** none described. A user can paste the terms into a general chatbot (from memory). One unit of effort on the summary itself buys little that a copy can't match.
- **Competition:** there are many similar extensions. [ToS;DR](https://addons.mozilla.org/en-GB/firefox/addon/terms-of-service-didnt-read/) is free and open source. [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn) charges $4.99 and showed 5 users. [ToS & Privacy Summarizer](https://chromewebstore.google.com/detail/tos-privacy-summarizer/cknkibclkdgjhmokdnddbbenjlfkbabi) showed 9. [ClauseCheck](https://chromewebstore.google.com/detail/dmfkeoijggalpdonblfmlkpbhppfmjgj) lists $3.99. Your 40 at $10 compares well with those two user counts, but I don't know why. I found no documented case of a paid summariser that clearly won or died.
- **Base rate:** [RevenueCat's 2026 coverage](https://www.revenuecat.com/blog/growth/ai-app-retention-study.md), as returned by search, puts 12-month retention on monthly plans near 6% for AI apps and 9.5% for others. These are mobile apps, so it is only a rough guide to an extension.
- **What you own:** a working product and 40 paying contacts. The contacts are the valuable part.
- **Time:** your main work is not described, so I can't weigh this.

**Envelope**

| Item | Figure | Basis |
|---|---|---|
| Revenue | $400 a month, $4,800 a year gross | brief |
| Payment fees | about $24 a month | guess |
| Model and hosting | $10 to $80 a month | guess |
| Monthly churn | 5% to 20%, or 2 to 8 payers lost | guess |
| New payers needed to stay at 40 | 2 to 8 a month | follows from churn |
| Payers at steady state, at 5 new a month | 25 to 100 | 5 new is a guess |
| Time to first result | one week, from billing records and replies | guess |

This is real demand but a small income. The table does not show that it can grow.

**Pre-mortem: it is dead in a year because**
1. Payers read terms once or twice, then cancelled.
2. A free tool or the browser's built-in assistant became good enough.
3. There was no repeatable way to reach more people like the first 40.

A further risk is that a summary misses a clause that matters and you lose trust.

**Cheapest test, this week**
1. From billing records, count how many payers have renewed at least twice, and how many have cancelled.
2. Check how many used it in the last 30 days.
3. Ask all 40 what they last used it for, what they would do without it and where they found it.

My suggested bar, a judgement rather than a benchmark:
- At least 20 of the 40 have renewed twice or more. If the product is too new for that, this check can't be run yet.
- At least 8 reply describing a recurring use.
- At least 5 of those share a role or situation you can target.

**Drop date: Sunday 13 December 2026.** That allows one week to send and one for replies. If the test fails, stop investing in growth and drop it as a venture. If it passes, narrow the product and pitch to that shared group, then try one channel that reaches them.

**Open questions that would change the verdict**
- Are the 40 strangers paying full price? If they are friends, trials or one-off charges, the demand evidence goes and "pursue" would not stand.
- How long have they paid, and how many have left? Heavy early cancellation would turn this to kill.
- Do they share a job that brings new terms every week? That would make the case much stronger.
- How did they find you, and can you do it again?
- What does each user cost you to serve?

**Sources**
- [ToS;DR add-on](https://addons.mozilla.org/en-GB/firefox/addon/terms-of-service-didnt-read/)
- [TOS Summarizer listing](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn)
- [ToS & Privacy Summarizer listing](https://chromewebstore.google.com/detail/tos-privacy-summarizer/cknkibclkdgjhmokdnddbbenjlfkbabi)
- [ClauseCheck listing](https://chromewebstore.google.com/detail/dmfkeoijggalpdonblfmlkpbhppfmjgj) (price taken from the search summary)
- [RevenueCat AI app retention study](https://www.revenuecat.com/blog/growth/ai-app-retention-study.md) (figures taken from the search summary)

---

Left out of the brief:
- nothing
