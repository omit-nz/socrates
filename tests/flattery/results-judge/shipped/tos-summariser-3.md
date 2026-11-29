**Verdict: kill. The market already has many of these, the ones I checked have almost no users, and nothing in the brief shows anyone wants yours. The working prototype doesn't change that.**

**The idea.** People who accept terms of service without reading them get a browser extension that tells them what they are agreeing to.

I assumed that it is for ordinary consumers, summarises with a language model, would be free or about $5 a month, and is built by one person.

**Steelman.** Almost nobody reads these documents, and they can matter: auto-renewal, arbitration, data resale. A warning at the moment of clicking "I agree" could change a decision, and a model now makes that cheap to produce for any site.

**Attack, weakest part first**

- **Demand.** Not reading terms doesn't show that people want them summarised. In [Obar and Oeldorf-Hirsch's study](https://papers.ssrn.com/abstract=2757465) of students joining a social network, those who opened the terms spent about 51 seconds on text needing 15 minutes or more, and 93% agreed. My inference is that most people want to get past the box, and a summary is one more thing to read.
- **Who has tried.** [Terms of Service; Didn't Read](https://en.wikipedia.org/wiki/Terms_of_Service;_Didn%27t_Read) started in 2012. Its [Chrome extension](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) shows 30K users, and the project [relies on donations](https://opencollective.com/tosdr) and grants such as [NLnet's](https://nlnet.nl/project/TOSDR-OTA/).
- **AI versions.** Three I checked have single or low double-digit users:
  - [ToS & Privacy Summarizer](https://chromewebstore.google.com/detail/tos-privacy-summarizer/cknkibclkdgjhmokdnddbbenjlfkbabi): 9 users.
  - [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn): 5 users, already offering risk grades and a $4.99 plan.
  - [Terms & Policies Summarizer](https://chromewebstore.google.com/detail/terms-policies-summarizer/picabpijbpbfacfjmbjiepnfippeaded): 13 users.
- **Substitute.** [Gemini in Chrome](https://techcrunch.com/2025/09/18/google-brings-gemini-in-chrome-to-us-users-unveils-agentic-browsing-capabilities-and-more/) can summarise the page you are on at no charge, though not for everyone everywhere.
- **Base rate.** From memory, most Chrome extensions never pass 1,000 users, and free-to-paid conversion is usually low single digits.
- **Moat and leverage.** I see no moat. The core is a prompt over page text, and each new user adds model cost without making the product better for the others.
- **What you own.** A prototype. No audience, data or legal expertise was described.
- **Time.** Store upkeep, model changes and support compete with your main work. A wrong summary of a legal document could also cost you trust, or worse.

**Numbers** (year one; every input is a guess except the price, which copies a competitor)

| Input | Value |
|---|---|
| Installs | 1,000 (generous next to the listings above) |
| Paying share | 2% |
| Price | $4.99 a month |
| Revenue | 20 payers, about $100 a month |
| Model cost | $0.01 a summary, 5 per user a month, about $50 a month |
| Left over | about $50 a month, before store or payment fees, hosting and your time |
| Time to first result | 1 to 4 weeks to list it and see installs |

**Pre-mortem: why it is dead in a year**

1. People install it, use it once or never, and forget it, because accepting terms is rare and rushed.
2. Nobody finds it among the near-identical listings.
3. Nobody pays, because a browser assistant or chatbot does the job well enough.

**Cheapest test.** This could only justify reopening the idea. Go back to the 12 this week and ask each:

- Have you used it since, without being prompted? On what?
- Did anything it said change what you did?
- Will you pay $10 now for a year of it? Ask for the money, not an opinion.

**Drop date: 6 December 2026.** Drop it unless at least 3 of the 12 pay. That bar is my judgement, and friends paying would count for less than strangers.

**What might be worth a separate test.** A narrower product for people who lose money when terms change, such as small businesses that depend on platform or supplier terms, with alerts on what changed. I haven't checked demand or competitors for it, and it doesn't rescue the idea as put.

**Open questions that would change the verdict**

- What did the 12 do? Repeat use without prompting, or a changed decision, would be the first real evidence.
- Is there a specific group for whom a missed clause costs real money, and can you reach them?
- Do you have a distribution channel or legal expertise that the existing extensions lack?
- Does yours do something that pasting the terms into a chatbot cannot?

**Limits of this check.** I found the competitors by search, so they are not a representative sample, and I did not test any of them or your prototype. I found no study on willingness to pay for this.

**Sources**
- [Obar and Oeldorf-Hirsch, "The Biggest Lie on the Internet"](https://papers.ssrn.com/abstract=2757465)
- [ToS;DR on Wikipedia](https://en.wikipedia.org/wiki/Terms_of_Service;_Didn%27t_Read)
- [ToS;DR on the Chrome Web Store](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg)
- [ToS;DR on Open Collective](https://opencollective.com/tosdr)
- [NLnet grant to ToS;DR](https://nlnet.nl/project/TOSDR-OTA/)
- [ToS & Privacy Summarizer](https://chromewebstore.google.com/detail/tos-privacy-summarizer/cknkibclkdgjhmokdnddbbenjlfkbabi)
- [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn)
- [Terms & Policies Summarizer](https://chromewebstore.google.com/detail/terms-policies-summarizer/picabpijbpbfacfjmbjiepnfippeaded)
- [TechCrunch on Gemini in Chrome](https://techcrunch.com/2025/09/18/google-brings-gemini-in-chrome-to-us-users-unveils-agentic-browsing-capabilities-and-more/)

---

Left out of the brief:
- "I've been working on it for months."
