**The idea:** people in shared flats, where one person usually holds the power and internet accounts, get an app that works out who owes what, so there's less mental arithmetic and awkward chasing.

**Assumptions:** you're in New Zealand, it's a consumer app that tracks and splits but doesn't move money, you'd build it on your own alongside other work, and you want some income from it.

**Steelman:** bills recur, one flatmate carries the risk, and chasing friends for money is unpleasant. A narrow NZ tool built around weekly rent and bank transfers could fit better than a global trip-splitting app.

## Attack

**1. The weakest part: splitting isn't the hard bit.** Dividing a power bill by four is trivial, and there are [free NZ calculators](https://www.keabudget.co.nz/flatmate-bills-splitter) for it. The pain is getting paid, and a tracker can only remind people.

**2. The field is crowded.**
- [Splitwise](https://en.wikipedia.org/wiki/Splitwise) is the well-known option and has raised about US$27–31M ([CB Insights](https://www.cbinsights.com/company/splitwise/financials)).
- Vendor blogs say its free tier now caps daily entries, which annoys users. The same blogs list [many free alternatives](https://split-circle.com/en/blog/splitwise-alternatives-2026), including Tricount, Splid and Spliit.
- [Acasa/Splittable](https://techcrunch.com/2017/08/22/acasa/amp/) aimed squarely at shared homes, raised money and was bought by Goodlord in 2021. I found no shutdown notice, but also no sign it became a big business.
- In the UK, [Split the Bills was bought by Unihomes](https://www.fintechfutures.com/fintech/unihomes-snaps-up-sheffield-based-fintech-split-the-bills). That model pays the suppliers and charges one monthly amount. It does more than split, and has drawn [complaints about cost and terms](https://uk.finance.yahoo.com/news/students-warned-beware-hidden-costs-080007582.html).

**3. Base rates (from memory):** most consumer apps never earn meaningful money. A free substitute that's good enough makes the odds worse.

**4. No moat or leverage.** The core is easy to copy. Each flat has to be won separately, and flats break up often, so you keep re-winning users.

**5. What you already own:** nothing I can see. The working folder is empty and you haven't mentioned an audience, a property manager contact or payments experience.

**6. Time:** the first version is cheap, but support, app store upkeep and marketing keep taking time from your main work.

## Rough numbers

| Input | Figure | Basis |
|---|---|---|
| NZ multi-person, non-family households | about 95,000 | My subtraction from [2023 Census figures](https://www.scoop.co.nz/stories/AK2411/S00185.htm); a loose proxy for flats |
| Price per flat | NZ$60 a year | Guess |
| 1% of flats paying | 950 flats, about $57,000 a year | Guess, and optimistic |
| 0.1% of flats paying | 95 flats, about $5,700 a year | Guess |
| Build a tracker | 2–6 weeks | Guess |
| Running cost | under $100 a month, excluding your time and marketing | Guess |
| First real answer on retention | 3 months or more | Guess: needs several bill cycles |

Collecting money would change these numbers a lot. NZ banks are [opening up payment APIs](https://www.mbie.govt.nz/open-banking), but you'd face accreditation or a paid intermediary, and probably financial-services obligations (the last part is from memory).

## Dead in a year: why

1. Flats stuck with bank transfers, a group chat or a free app, and wouldn't pay.
2. One keen bill-holder signed up, the others didn't, and usage faded.
3. Growth stalled because each flat cost effort to win and then dissolved.

## Cheapest kill test

This week, talk to 10 people who hold the bills for their flat and aren't close friends of yours.
- Ask what happened with the last bill, who paid late and what they've tried.
- Then ask for NZ$20 up front, refundable, for a service that collects everyone's share automatically. Check what you can lawfully take before accepting money.
- **Pass:** at least 3 of the 10 pay.
- **Drop date: Sunday 6 December 2026.**

This tests the narrower collecting version, since that's the only one I think might have something. Students may be moving out for summer (from memory), so try working flatters.

## Verdict

**Kill:** a split-and-track app enters a field full of free options, doesn't solve getting paid, and I found no evidence that NZ flats would pay for another one.

## Questions that could change this

- Do you mean an app that **collects** the money or pays the suppliers? That's a different idea. I found no NZ service doing it, though one limited search doesn't show there isn't one, or that anyone wants it.
- Do you have cheap access to many flats, such as through a property manager, student accommodation provider or power retailer?
- Have bill-holders already asked you for this, or paid for a workaround?
- Is this only for your own flat or for learning? If so, the business case doesn't matter, but an existing free app would still save you the work.
