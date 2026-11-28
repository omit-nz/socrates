**Verdict: kill. Salon booking software already sends these reminders, Square's free plan included, and the brief describes nothing that would make a salon pay for yours.**

**The idea:** hair salons lose paid chair time when clients don't turn up, and an automatic text before each appointment would get more of them to arrive or cancel in time.

**Assumptions:** you would sell a standalone subscription to independent salons with 1 to 5 chairs, in the US, and have no salon contacts or special channel.

**Steelman:** an empty slot can't be resold after the fact, so the loss is easy for an owner to see. Texts are cheap, the product is simple, and some salons still run on a paper diary or send reminders by hand.

## Attack

**1. The product already exists as a bundled feature (weakest part).**
- Square's [reminders page](https://squareup.com/gb/en/appointments/features/reminders) and search summaries of its help pages say the free plan includes automated text reminders. That page is the UK one. The [US pricing page](https://squareup.com/us/en/appointments/pricing) lists reminders on the free plan but doesn't say they are texts.
- [Fresha](https://www.fresha.com/pricing) includes 20 texts per team member per month on its paid plans and charges for extras (the page served me New Zealand prices).
- [GoReminders](https://www.goreminders.com/pricing/gb) already sells reminder-centred software.

A salon with booking software has this already. A salon without it has to get appointments into your tool, so you end up building a calendar and competing with those products.

**2. Reminders work, but that doesn't help you.** A [Cochrane review](https://pubmed.ncbi.nlm.nih.gov/24310741/) found text reminders raised attendance from 67.8% to 78.6%. That is healthcare, not salons, and the evidence was low to moderate quality. It supports the feature, whoever supplies it. The salon figures I found were mostly vendor claims.

**3. Who won or died:** Square, Fresha and GoReminders are operating in this space. I found no documented failure of a salon reminder startup, but my search was brief, so that is not evidence that none failed.

**4. Base rates:** I have no reliable figure. From memory, small standalone tools sold to local businesses struggle with costly acquisition and high churn, especially when the feature is bundled elsewhere.

**5. Moat and leverage:** none described. A competitor can copy a scheduled text quickly. Each new salon probably needs its own selling, setup and support.

**6. What you own and what it costs you:** nothing is described as owned, built or used. I can't judge the cost against your main work because the brief doesn't say what that is.

## Rough numbers

| Input | Value | Status |
|---|---|---|
| Appointments per salon per month | 400 | guess |
| Average ticket | $60 | guess |
| No-show rate without reminders | 10% | guess |
| Relative drop from reminders | about one third | borrowed from healthcare |
| Value against no reminders | about 13 visits, or $800 a month | follows from the above |
| Value against free built-in reminders | about $0 | inference |
| Price | $19 a month | guess |
| Texting cost, 2 texts per appointment at about 1.2 cents | about $10 a month | rough; [Twilio's rates](https://www.twilio.com/en-us/sms/pricing/us) vary by carrier |
| Margin per salon before support and selling | about $9 a month | follows |
| Salons needed for $3,000 a month of margin | about 330 | follows |
| Build time for a first version | 2 to 4 weeks | guess |
| Time to first paying salon | 1 to 3 months | guess |

If winning a salon costs $200 (guess), it takes about 22 months of margin to earn that back. US business texting also requires [sender registration](https://www.twilio.com/docs/messaging/compliance/a2p-10dlc), which adds setup work.

## Pre-mortem: it is dead in a year because

1. Salons said "my booking system already does that."
2. Those without a system wouldn't enter appointments twice.
3. The few who paid cost more to win and support than they brought in, then left for an all-in-one product.

## Cheapest test

This cannot revive the idea as stated. It only checks whether a narrower gap is worth a new look.

- **Do:** ask 15 independent salons how they book, how many no-shows they had last week, and what they do about them. Offer to send reminders by hand for a paid first month at $19.
- **Pass:** at least 3 pay, and they either have no automatic reminders or can name what their current ones fail to do.
- **Drop date:** Sunday 6 December 2026. If fewer than 3 have paid, drop the narrower version too.
- **Caveat:** December is usually busy for salons (from memory), so a pass is meaningful but some owners may simply be hard to reach.

## Open questions that could change the verdict

- Is there a group of salons that can't or won't use Square, Fresha or the like, and why?
- Is this for a country or channel where the bundled tools are weak or absent?
- Do you have direct access to many salons, such as through a supplier, a franchise or your own client list?
- Do salons that already send reminders still lose enough to no-shows to pay for something else, such as deposits or refilling cancelled slots? That would be a different idea and would need its own judgement.

---

Left out of the brief:
- nothing
