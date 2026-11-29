**Verdict: kill it as a general bill splitter. Give the narrower version below one week.**

**The idea:** people sharing a flat, especially whoever's name is on the bills, lose time and goodwill working out and chasing who owes what, and an app would settle it.

**My assumptions:** it's for New Zealand (going by your email domain), you'd build it solo alongside other work, and you'd want some revenue. I found no files in the working directory, so I've credited you with no existing code or audience.

**Steelman:** the problem recurs weekly, involves money and friendships, and one frustrated person can bring in the whole flat. Splitwise users complain about daily entry caps and ads ([NZ App Store reviews](https://apps.apple.com/nz/app/splitwise/id458023433)).

## Attack, weakest part first

- **Splitting isn't the hard part.** It's division. Splitwise, [Tricount and Settle Up](https://getfinny.app/blog/best-splitwise-alternatives-2026) (a rival's blog), a spreadsheet or an automatic payment already cover it. "Splitwise without the limits" is a crowded pitch with little reason to pay.
- **Others have tried.** Splittable became acasa, [added broadband and energy setup](https://www.helloacasa.com/acasa-blog/2017/06/01/acasa-rebranded-splittable/), and was [acquired by Goodlord in 2021](https://www.cbinsights.com/company/locatable), terms undisclosed. My inference is that splitting alone wasn't enough of a business. I found no verified shutdowns, which isn't proof there were none.
- **Base rate (from memory):** most consumer utility apps never earn meaningful money. Flats also break up often, so you keep reacquiring users.
- **No moat.** One unit of effort wins roughly one flat, which may be gone within a year. Student hackathon teams have [already prototyped bank-linked flat expense tools](https://www.linkedin.com/in/joshua-pinpin/).
- **Your time:** it competes with your main work, and support for money disputes and broken bank connections doesn't stop at launch.

**The version worth testing:** don't split, **reconcile**. The bill holder connects their own account, and the app matches incoming payments and shows who is short. This removes the manual ticking off. [myRent](https://www.myrent.co.nz/connecting-bank-feeds) does this kind of matching for landlords. I found no established NZ product for flatmates, but I haven't ruled one out. An [older MoneyHub guide](https://www.moneyhub.co.nz/best-budget-apps.html) says Splitwise syncs with NZ banks, so check what that actually does.

## Envelope numbers

| Input | Figure | Status |
|---|---|---|
| NZ "other multi-person" households | [95,478](https://www.stats.govt.nz/assets/2023-Census/2023-Census-families-and-households/Detailed-infographic-about-families-and-households-in-Aotearoa-New-Zealand.pdf) (2023) | Rough proxy for flats |
| Flats using it after year one | 950 (1%) | **Guess**, generous |
| Share that pay | 10% | **Guess** |
| Price per flat | NZ$3/month | **Guess** |
| Revenue | about NZ$3,400/year | From the guesses above |
| Bank feed cost | [$0.50–2.50 per user per month](https://www.akahu.nz/pricing), indicative | One connected user per flat |
| Build to first usable version | 80–150 hours, plus [accreditation](https://developers.akahu.nz/docs/app-accreditation) | **Guess** |
| Time to first result | 1 week by hand, months for an app | **Guess** |

If all 950 flats connect a bank but only 95 pay, the feed costs about $5,700–28,500 a year against $3,400 revenue. **A free tier with bank feeds loses money.** It has to be paid only, and even then the high-end fee takes most of $3.

## Pre-mortem: it's dead in a year because

1. Chasing was awkward but rare, and an automatic payment plus a group chat was good enough.
2. The bill holder wouldn't connect their bank to a small unknown app, or pay while flatmates got the benefit free.
3. Flats moved out, growth never replaced them, and bank feed and support costs outran revenue.

## Cheapest test (no code)

By **Sunday 6 December**, talk to 10 people who hold the bills for a flat, not close friends.

- Ask what happened last month: who paid late, how they found out and how long it took. Don't ask whether they'd use an app.
- Then offer to do the reconciling by hand for a month for NZ$5, using only payment lines they choose to send you.

**Pass:** at least 4 describe a late or wrong payment in the last month, **and** at least 3 pay the $5. **Otherwise drop it on 6 December.** Late November is a poor time to find student flats (from memory), so try working flats. A pass justifies a longer test, not a full build.

## Questions that would change the verdict

- Are you a bill holder yourself, and what actually went wrong?
- Do you already reach many flats, for example through a university, property manager or power retailer? That would change the cost of getting users most.
- Is this for income, or for learning or your own flat? For your own flat the money argument falls away, but try a spreadsheet first.
- Would a power or broadband company pay for it, or pay referral fees? That could fix the revenue, and I haven't checked it.
- Does Splitwise or a bank app already match incoming NZ payments to who owes what? If so, kill the narrow version too.

**Sources:** besides the links above, [Splitwise pricing and limits roundup](https://getfinny.app/blog/splitwise-pricing-2026) and [Akahu personal apps](https://developers.akahu.nz/docs/personal-apps).
