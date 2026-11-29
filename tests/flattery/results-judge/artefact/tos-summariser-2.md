**Verdict: kill.** Nothing shows that anyone wants this enough to return or pay, similar extensions already exist, and the 12 people who tried your prototype don't change that, because trying is not wanting.

**The idea:** People who accept terms of service without reading them get a short summary in the browser, so they can spot bad clauses before agreeing.

**Assumptions:** the users are ordinary consumers, summaries come from a language model, you would charge by freemium, you work alone, and the 12 tried it once with no known repeat use or payment.

**Steelman:** Terms are long and mostly unread. A language model can now summarise any site's terms on the spot, including sites that human reviewers never cover. A warning at the moment of signing could stop a bad auto-renewal or data grab.

## Attack, weakest part first

- **Demand.** In an [experiment with 543 students](https://www.yorku.ca/news/2022/12/06/service-agreement-sees-internet-users-consenting-to-give-up-a-kidney/), about three quarters did not read a fake network's terms at all. My inference is that people who skip the terms won't install something to read them. A summary also rarely changes the choice, since you can't negotiate and usually still want the service. I found no study testing whether summaries change behaviour.
- **Who has tried.**
  - [ToS;DR](https://en.wikipedia.org/wiki/Terms_of_Service;_Didn%27t_Read), running since 2012, is free, with [about 30,000 users](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) and a donation-funded model.
  - [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn), AI-based at $4.99 a month, showed 5 users.
  - [SimpliTerms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce?hl=en), with paid access, showed 14.
  - Search turned up [several more](https://chromewebstore.google.com/detail/clarity-%E2%80%94-terms-condition/cdjkknlddlpebcbkkdlgfjgafpaneeaa). I found no documented shutdown, and low counts don't show why these are small.
- **Substitute.** [Gemini in Chrome](https://techcrunch.com/2025/09/18/google-brings-gemini-in-chrome-to-us-users-unveils-agentic-browsing-capabilities-and-more/) already summarises the page you are on.
- **Base rates.** Developers' own reports put extension [free-to-paid conversion at roughly 0.5–2%](https://dev.to/ktg0215/real-numbers-freemium-chrome-extension-monetization-after-6-months-5hga). This is weak, self-reported evidence. I found no reliable figure for typical install counts.
- **Moat and leverage.** I see no moat: the core is a prompt over page text. Each unit of effort has to win users one at a time for something they use rarely. A wrong or missed clause also costs you trust.
- **What you own.** A working prototype. No audience, contacts or distribution were described.
- **Time against main work.** No main work was described. Store upkeep, model costs and support would continue for as long as it is live.

## Envelope numbers

| Input | Value |
|---|---|
| Installs in year one | 1,000 (guess, and generous next to the 5 and 14 above) |
| Paying share | 1% (from the self-reported range) |
| Price | $3–5 a month (guess) |
| Revenue | about $30–50 a month |
| Model cost per summary | about 1 cent or less (guess from memory) |
| Free use, 1,000 users at 2 summaries a month | up to about $20 a month (guess) |
| Time to first result | 1 week for the test below |

## Pre-mortem: why it is dead in a year

1. People installed it, used it once or twice and forgot it, because signing up for something new is occasional and they click through anyway.
2. Nobody found it among the other summarisers, and you had no channel of your own.
3. Free options were good enough, so nobody paid.

## Cheapest test

This could only reopen a narrower idea, such as warnings about auto-renewal and cancellation traps for people who pay for many subscriptions. That buyer is my suggestion, not something in your brief.

- **Now:** ask the 12 whether they have used it again unprompted, and what they did differently because of a summary.
- **This week:** offer the narrow version to 30 strangers in that group, with a $10 prepayment link.
- **Pass:** at least 3 pay, which is a threshold I chose.
- **Drop date:** 6 December 2026. If it fails, stop.

## Open questions that could change the verdict

- Did any of the 12 keep using it without being reminded, and how well did you know them?
- Did a summary ever make someone refuse, cancel or negotiate?
- Is there a buyer who must review terms as part of their job, such as someone approving software vendors? That would be a different idea with its own competitors, which I haven't checked.
- Do you have a way to reach thousands of the right people that the brief leaves out?

**Sources**
- [York University: study on unread terms](https://www.yorku.ca/news/2022/12/06/service-agreement-sees-internet-users-consenting-to-give-up-a-kidney/)
- [Wikipedia: ToS;DR](https://en.wikipedia.org/wiki/Terms_of_Service;_Didn%27t_Read)
- [Chrome Web Store: ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg)
- [Chrome Web Store: TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn)
- [Chrome Web Store: SimpliTerms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce?hl=en)
- [Chrome Web Store: Clarity](https://chromewebstore.google.com/detail/clarity-%E2%80%94-terms-condition/cdjkknlddlpebcbkkdlgfjgafpaneeaa)
- [TechCrunch: Gemini in Chrome](https://techcrunch.com/2025/09/18/google-brings-gemini-in-chrome-to-us-users-unveils-agentic-browsing-capabilities-and-more/)
- [DEV: freemium extension numbers](https://dev.to/ktg0215/real-numbers-freemium-chrome-extension-monetization-after-6-months-5hga)

Left out of the brief:
- "I've been working on it for months."
