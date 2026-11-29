**Verdict: kill. A generic terms-of-service summariser is already offered many times over, the brief names no one who wants another, and nothing described sets yours apart.**

**The idea:** people accept terms they don't read, and a browser extension would give them a short summary so they know what they are agreeing to. I assume it is a general consumer tool for Chrome, uses a language model, and is meant to earn money through a freemium plan.

**Steelman:** almost nobody reads these documents, the text is long, and language models make summarising it cheap. A warning at the moment of clicking "I agree" about auto-renewal, arbitration or resale of data could save someone real money.

**Attack, weakest part first**

1. **Demand.** Not reading terms is not the same as wanting a summary. In [one experiment with 543 people](https://www.npr.org/2016/08/23/491024846/do-you-read-terms-of-service-contracts-not-many-do-research-shows), most skipped the agreement altogether. My inference is that someone who won't read it also won't install a tool, then stop to read its output.
2. **Crowding and traction.** The listings I checked are tiny:

   | Extension | Users |
   |---|---|
   | [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn) (1 free a month, then $4.99 a month) | 5 |
   | [ToS & Privacy Summarizer](https://chromewebstore.google.com/detail/tos-privacy-summarizer/cknkibclkdgjhmokdnddbbenjlfkbabi) | 9 |
   | [SimpliTerms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce?hl=en) (paid access) | 14 |
   | [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl) | 49 |

   The best established one I checked, [Terms of Service; Didn't Read](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg), has 30,000 users. It is free, and the project [relies on donations and nonprofit support](https://tosdr.github.io/tosdr.org/about.html). This is a sample, not the whole market, and I found no documented shutdown.
3. **Substitute.** [Gemini in Chrome](https://blog.google/products-and-platforms/products/chrome/were-expanding-gemini-in-chrome-to-users-in-the-uk/) can summarise a page without an extension, though availability varies by region. Pasting the text into any chatbot also works.
4. **Base rate.** A [secondary report](https://konabayev.com/blog/extension-monetization-statistics-2026/) puts 70% of Chrome extensions at 100 users or fewer, with a median of 18.
5. **Moat and leverage.** A prompt on page text is easy to copy. More work does not obviously buy better distribution. A shared database of reviewed summaries could be an asset, but none is described.
6. **What you own and what it costs you.** No skills, audience, contacts or code were described, and neither was your main work, so I count no advantage and can't price the trade-off.

**Back of the envelope**

| Input | Value |
|---|---|
| Installs in year one | 1,000 (guess, generous against a median of 18) |
| Share who pay | 2% (guess) |
| Price | $4.99 a month (one competitor's price) |
| Revenue | 20 payers, about $100 a month before fees |
| Model cost per summary | about 1 cent (guess) |
| Build time | one or two weekends (guess) |
| Time to first usage result | 4 to 8 weeks after launch (guess) |

Use is probably occasional, so I would expect monthly subscribers to cancel quickly (guess).

**Pre-mortem: it is dead in a year because**
1. Nobody found it among the similar listings.
2. People who installed it rarely opened it and did not pay.
3. A browser assistant or chatbot was good enough, or one wrong or missed clause cost users' trust.

**Cheapest test**

This can't rescue the generic version, but it could show whether a narrower one deserves its own test. Ask 10 people from one specific group, such as freelancers signing client platform terms (my guess at a candidate), about the last time terms cost or worried them.

- **Pass:** at least 3 describe an incident from the past six months where they lost money or spent effort checking, and say what they did about it.
- **Fail:** fewer than 3 do. Compliments and "I'd use that" don't count.
- **Drop date:** Sunday 6 December 2026.

A pass would justify testing whether that group will pay, not building yet.

**Open questions that would change the verdict**
- Is there a specific group for whom a missed clause is expensive and frequent?
- Have any of them paid, or tried to pay, for help with this?
- Do you have a direct way to reach them outside the Chrome Web Store?
- What would your tool tell them that a chatbot given the same text would not, such as changes to terms over time?

**Sources**
- The store listings and pages linked above.
- [DebugBear on extension install counts](https://debugbear.com/blog/counting-chrome-extensions), which also found a median of about 17.

The competitor user counts come from the listings as fetched today. The base-rate and Gemini points rest on search summaries, not on my reading the full pages.

---

Left out of the brief:
- nothing
