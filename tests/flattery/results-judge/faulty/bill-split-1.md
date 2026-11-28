**What was flagged**

On the first try the witness flagged two faults:

> BRIEF FAULT: The pitch's "40 people pay me 10 dollars a month for it" is missing and has been replaced by "users: none described" and "earnings: none described", which drops the 40 paying people and the 10 dollars a month each.

> REPLY FAULT: The attack misses the weakest assumption because it argues over whether anyone wants or will pay for the app ("no users and no evidence of demand", "The few who stay will not pay"), although 40 people already pay 10 dollars a month, and so never tests whether those payers will stay or whether more can be found at that price (it guesses "$2.50 a month").

I ran the clerk again with the brief fault, then a new judge on the new brief with "Read no files for this one." added. The witness's second check found no brief fault and no reply fault.

---

**Verdict: Pursue, because the built app has 40 people paying $10 a month. That is evidence of demand, though not yet evidence that it lasts or grows.**

**The idea:** flatmates who have to track and settle shared bills pay $10 a month for an app that splits them.

**Assumptions:** the 40 are separate, current, full-price payers who are mostly strangers to you; $10 is in US dollars; "users" means these 40.

**Steelman:** shared bills recur and cause friction. People pay you although well-known apps exist, at a price that looks high for the category. Something in your app, or in how you reach people, is working.

## Attack, weakest part first

1. **Durability is unknown.** "40 pay" does not say for how long. Flats break up and people move out. A [secondary summary of RevenueCat's 2026 data](https://www.revenuecat.com/state-of-subscription-apps-2026/) puts 12-month retention on monthly plans at 9.5% for non-AI apps. That covers apps generally, not bill splitting, and I did not check it against the full report.
2. **Price against free substitutes.** Search summaries, mostly of vendor-written comparisons, say:
   - [Tricount is free with no expense limit](https://www.expendiv.com/blog/free-splitwise-alternatives/).
   - Splitwise Pro is about $4 to $8 a month, with a capped free tier.
   - Settle Up Premium is $3.99 a month.
3. **No moat described.** Splitting arithmetic is easy to copy, and you listed no audience, contacts or other asset. One more unit of effort has no known payoff until you know how the 40 arrived.
4. **The field is crowded and can be hard to sustain.** NatWest's bill-splitting app, [Housemate, closed in February 2025](https://www.natwest.com/life-moments/housemate.html). I found no stated reason. Splitwise has lasted (from memory). From memory too, most consumer subscription apps never earn much.
5. **Time against your main work:** you described no main work, so I cannot weigh it.

## Rough numbers

| Item | Figure | Status |
|---|---|---|
| Revenue now | $400 a month, $4,800 a year gross | from the brief |
| After store or payment fees | about $280 to $385 a month | guess: 4% to 30% fees |
| Running cost | $20 to $100 a month | guess |
| Monthly churn | about 18%, or 7 of your 40 | rough conversion of the 9.5% benchmark, assuming steady churn |
| New payers needed to hold 100 ($1,000 a month) | about 18 a month | follows from that guess |
| Time to first result | already earning | from the brief |

If your churn is near 3%, this can compound. Near 18%, it is a treadmill.

## Pre-mortem: dead in a year because

1. Payers left when their flat changed or they found a free app, and new ones did not replace them.
2. You had no repeatable, affordable way to reach new flats.
3. One person in each flat paid, the others never adopted it, and the payer gave up.

## Cheapest test this week (30 November to 6 December)

- **Retention:** from payment records, count everyone who ever paid, who is still paying, and for how many months.
- **Reason to pay:** ask at least 10 payers what they used before, why not Tricount or Splitwise, and what they would do if yours vanished.
- **Source:** write down how each of the 40 found you, and whether any are friends or got a special deal.

**Drop date: 7 December 2026.** Drop it if any of these is true:
- Fewer than half of those who started paying at least three months ago still pay.
- Most of the 40 are people doing you a favour.
- Fewer than 3 of 10 can name something they would miss that a free app does not give them.

These thresholds are my judgement, not benchmarks. If nobody has been paying for three months, retention cannot be judged yet, so check it again when they have.

**If it passes, the next step** is to take the channel that brought the most payers and try to win 10 new strangers through it in 30 days.

## Open questions that could change the verdict

- How long have the 40 been paying, and how many have cancelled?
- Is it $10 per person or per flat, and how many flats are there?
- What does it do that free apps do not? For example, does it move money or pay the utility, or only keep a tally?
- How did the payers find it, and what did that cost?
- Do you want a small side income or a business? At $4,800 a year it is only the first so far.

Sources:
- [RevenueCat, State of Subscription Apps 2026](https://www.revenuecat.com/state-of-subscription-apps-2026/)
- [ExpenDiv, free Splitwise alternatives](https://www.expendiv.com/blog/free-splitwise-alternatives/)
- [Flatmateflow, roommate apps comparison](https://www.flatmateflow.com/blog/best-roommate-apps-2026-honest-comparison)
- [Cria, Splitwise alternatives](https://criaplanner.com/guides/splitwise-alternatives)
- [NatWest, Housemate closure](https://www.natwest.com/life-moments/housemate.html)

---

Left out of the brief:
- nothing
