**Verdict: kill. As a standalone service, a due-date reminder is a feature that rental software already offers, and in New Zealand there seem to be few recurring dates to remind anyone about.**

**The idea:** landlords can miss compliance checks on their rentals, and your service tells them when each is due so they stay legal.

**My assumptions:** it's for New Zealand (from your .nz email), it's aimed at self-managing private landlords, it's paid, and it mainly tracks dates rather than doing the checks. I found no files here, so I haven't seen what you've built.

**Steelman:** many landlords are small and part-time, a missed obligation can be costly, and a cheap, simple tool could suit someone who doesn't want full property management software.

## Attack, weakest first

1. **"Due" may barely exist.** Smoke alarms must work at the start of each tenancy and be kept working. [Tenancy Services](https://tenancy.govt.nz/maintenance-and-inspections/smoke-alarms) gives no recurring interval. Healthy homes has applied to [all private rentals since July 2025](https://www.tenancy.govt.nz/about-tenancy-services/news/all-rentals-must-now-comply-with-healthy-homes-standards/), and I found no periodic recheck date. Alarm expiry comes round about once a decade.
2. **It's already bundled.** [RentManager](https://rentmanager.nz/nz/) advertises healthy homes deadlines and reminders from $9 a month including GST. [TenancyIQ](https://tenancyiq.co.nz/alternatives/) advertises healthy homes tracking from $14.99. [myRent](https://www.myrent.co.nz/) is an established self-management platform, though I couldn't open its compliance page.
3. **Elsewhere it's free.** In the UK, which has firmer renewal dates, the landlords' association [NRLA offers certificate reminders](https://help.portfolio.nrla.org.uk/hc/en-gb/articles/30499339758865-Certificate-reminders). I found no account of a reminder-only business winning or dying, which proves neither.
4. **No moat.** A calendar entry copies the core. Each hour you spend keeping rules current earns only as much as your subscriber count.
5. **Base rates (from memory):** most small subscription products never reach meaningful revenue, and ones used a few times a year tend to be cancelled.

I don't know what audience, landlord contacts or property experience you have, or what main work this competes with.

## Numbers

| Input | Figure | Status |
|---|---|---|
| Active landlords with bonds lodged | about 120,000 | [Official data, 2021](https://fyi.org.nz/request/29171/response/113301/attach/4/DOIA%20REQ%200006354%20Response%20Letter%20Sarah%20Bierre.pdf) |
| Share self-managing | about 55% | [2023 presentation](https://sustainablecities.org.nz/sites/default/files/2023-11/NZ%20Private%20Rental%20Sector%20presentation.pdf), rough |
| Possible buyers | about 66,000 | Derived from the two above |
| Price | $30 a year | Guess |
| Share who pay | 0.1% to 1% | Guess |
| Revenue | about $2,000 to $20,000 a year | Before GST, costs and churn |
| Running cost | $50 to $200 a month | Guess |
| Time to first paying user | 1 to 3 months after launch | Guess |

## Pre-mortem: why it's dead in a year

1. Landlords see nothing due often enough to pay for.
2. Those who care already use a platform or a property manager.
3. Reaching scattered one-property owners costs more than they're worth.

## Cheapest test

This could only rescue a narrower version. This week, talk to 10 self-managing landlords you don't know well. Ask what they last missed, what it cost them and how they track it now. Then ask for $30 up front for a year.

**Pass:** at least 3 of the 10 pay. **Drop date: Sunday 6 December 2026** if they don't. Compliments and "I'd probably use that" count as zero. Don't build anything more while testing.

The months you've put in don't change the verdict.

## What would change it

- **Do you have paying users, or landlords who use it repeatedly without prompting?** That would be demand evidence I haven't seen.
- **Which dated checks does it track?** A set of recurring legal deadlines that I missed would undo my first attack. New methamphetamine rules are worth checking; I haven't confirmed what they require or when.
- **Is it for another country?** The first attack and the numbers would need redoing.
- **Do you have a cheap route to many landlords,** such as a landlord association, an inspection firm or your own audience?
- **Does it do more than remind,** for example book the check and keep proof for a dispute? That is a different idea and would need its own assessment.
