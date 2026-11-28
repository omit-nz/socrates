**The idea as I read it:** people in NZ flats, especially whoever has the power and internet in their name, struggle to work out and collect what each person owes, and an app would make that quick and less awkward.

**My assumptions:** you're in NZ (from your .nz address), it's a consumer app meant to earn money, you'd build it solo in spare time, and you have no existing audience of flatters.

**Steelman:** the problem recurs, one person carries the risk, money between flatmates causes friction, and each user who joins brings the rest of the flat.

## Attack

**1. There's no difference yet, which is the weakest part.** "Splits bills" is already free in a crowded field:
- Splitwise is the default. Its free tier caps you at [4 expenses a day](https://kb.splitwise.com/pro/what-is-splitwise-pro), which I'd expect a flat with a few bills a month to rarely hit.
- NZ already has [Flatchat](https://play.google.com/store/apps/details?id=nz.co.flatchat.app), a [free-to-use web splitter](https://www.keabudget.co.nz/flatmate-bills-splitter) and [Flatly](https://qvt.co.nz/work/flatly), which was in closed beta with payments on its roadmap.
- The non-app answer is a [flat account](https://www.bnz.co.nz/personal-banking/life-moments/sort-flatting-finances) with automatic payments.

**2. The hard part isn't the arithmetic.** It's getting paid. An app that records a debt still leaves someone chasing it.

**3. Precedent is poor.** [Acasa (formerly Splittable)](https://techcrunch.com/2017/08/22/acasa/) raised about $1.2m and reported 150,000 downloads by 2017. It was [bought by a lettings platform](https://thenegotiator.co.uk/news/acasa-app-which-helps-tenants-manage-household-bills-and-split-costs-between-flatmates-will-become-part-of-goodlord-platform/) in 2021. One weak source says it closed in 2023. From memory, most consumer apps like this earn very little.

**4. No moat, little leverage.** A split screen is easy to copy. Flats break up, often yearly, so you keep re-winning users.

**5. What you own and what it costs you:** I found no files here, and I don't know your skills, contacts or main work. My guess is 150–300 hours for a decent first version, plus support, all taken from that work.

## Envelope

| Input | Figure |
|---|---|
| NZ "other multi-person households" (rough proxy for flats) | [95,478](https://www.stats.govt.nz/assets/2023-Census/2023-Census-families-and-households/Detailed-infographic-about-families-and-households-in-Aotearoa-New-Zealand.pdf) (2023 Census) |
| Share you win | 1% ≈ 950 flats (guess, and optimistic) |
| Share of those that pay | 10% (guess) |
| Price | NZ$4 per flat per month (guess) |
| **Revenue** | **about NZ$4,600 a year** |
| Revenue if every one of those flats paid | about NZ$46,000 a year |
| Build time | 150–300 hours (guess) |
| Running cost | low for a splitter; unknown with bank connections |
| First real signal | 1 week by asking; months by building |

## Pre-mortem: why it's dead in a year
1. Flats stayed with Splitwise, a spreadsheet or automatic payments.
2. One keen person installed it, the others didn't, and it was abandoned.
3. Almost nobody paid, and support and bank-connection costs outran the income.

## The one version worth testing
The bill payer forwards or uploads a bill, each person's share is requested, incoming bank payments are matched automatically, and reminders go out without the payer having to nag.

NZ [open banking rules took effect in December 2025](https://www.mbie.govt.nz/about/news/open-banking-regulations-now-in-force), which may make this more practical. I haven't confirmed what access would cost you, through Akahu or otherwise, and others can use the same access.

## Cheapest test
This week, talk to 10 people who have bills in their name, from at least 5 different social circles. Build nothing.
- Ask what happened with the last power bill: how long it took to get paid, and whether they ended up out of pocket.
- Only then describe the chasing version, and ask for a NZ$20 refundable pre-order.

**It passes** only if at least 4 report late or missing payments in the last two months **and** at least 3 pay the $20. These thresholds are my judgement, not a benchmark.

**Drop date: Sunday 6 December 2026.** If it fails, drop it. Late November is an awkward time to ask students, so try working flatters too.

## Verdict
**Kill the generic bill splitter; park the payment-chasing version until the 6 December test, because collection is the only gap I can see and demand for it is unproven.**

## What would change the verdict
- Do you have a specific pain from your own flat that existing tools failed to fix?
- Do you have cheap access to many flats, such as through a property manager, students' association or power retailer?
- What does bank payment matching cost per flat per month? If it's near NZ$4, the paid version doesn't work.
- Is this for income, or for your own flat and the learning? For the latter, the revenue figures don't matter, but a spreadsheet may still do.
- Has Flatly or anyone else shipped payment collection? I didn't confirm their current status.
