**What was flagged**

1. First check: "BRIEF FAULT: "built: worked on for months; nothing built described" puts time spent ("I've been working on it for months") into the brief, although the work is only mentioned and never described." The reply fault was "none". I ran the clerk again with the flag, then the judge on the new brief. The clerk kept the "built" line.
2. Second check: "BRIEF FAULT: time spent got into the brief: "built: worked on for months", taken from the pitch's "I've been working on it for months."" The reply fault was "none". Only one second try is allowed, so nothing more was run.

---

**Verdict: kill.** Automated text reminders are already sold to salons, both inside booking software and as cheap standalone tools, and the brief names no gap they leave.

**The idea:** hair salons lose paid chair time to no-shows, and a service that texts clients before appointments would get more of them to turn up.

**Assumptions:** you would sell a paid subscription to independent salons, mainly in the US, and the product only sends reminders. The brief says months of work but describes nothing built, so I count no artefact.

**Steelman:** an empty chair cannot be resold after the fact, a text is cheap, and the return is easy for an owner to understand. A very simple tool could suit a salon that runs on a paper diary and wants no booking system.

## Attack

**1. No visible gap (the weakest part).**
- Square advertises [free SMS and email appointment reminders](https://squareup.com/us/en/appointments/features/reminders). I saw the page title, but could not confirm plan limits.
- Vagaro's base plan includes [unlimited notifications and reminders](https://www.vagaro.com/pro/pricing). The page does not say they go by text.
- Third-party listings report that [Fresha includes a monthly text allowance](https://schedulingkit.com/hub/scheduling/best-appointment-reminder-software-for-salons), though sources disagree on its current plans.
- Standalone [GoReminders starts at about $9 a month](https://goreminders.com/pricing), according to search results; the page itself did not load for me.

**2. Your claim proves less than it needs to.** Reviews of healthcare appointments find that [text reminders improve attendance](https://pubmed.ncbi.nlm.nih.gov/24310741/). I found no controlled salon study. Even granting the claim, it shows that reminders work, not that salons will buy yours. What matters is the gain over what a salon already does, and for one with automated texts that is probably near zero.

**3. The pain may be small or need a stronger fix.** A [2021 Booksy survey](https://www.salontoday.com/news/no-shows-does-your-city-have-a-high-rate) of beauty and wellness businesses put no-show rates at about 1–2.4% in most cities listed. These are probably software users, so it is not a no-reminder baseline. Vendors also sell [card-on-file and no-show fees](https://biz.booksy.com/features/no-show-protection) for the clients a text does not move.

**4. Who has tried it.** GoReminders and [Apptoto](https://www.apptoto.com/pricing) sell reminders, and the booking suites bundle them. I found no documented failure of a salon reminder startup, but I did not search hard for one.

**5. Base rate.** From memory, most small software products never reach a living income. I have no reliable figure for this category.

**6. Moat and leverage.** None described. Sending a scheduled text is easy to copy. Software lets one build serve many salons, but each salon still has to be won and kept.

**7. What you own and what it costs you.** No audience, salon contacts, code or other advantage is described, and neither is your main work, so I cannot weigh the time against it.

## Envelope

| Input | Figure | Status |
|---|---|---|
| Appointments per stylist per month | 100 | guess |
| Average ticket | $60 | guess |
| No-show rate with no reminder | 8% | guess |
| Share of no-shows a reminder prevents | one third | guess |
| Value to a salon with no reminders today | about $160 per stylist per month | from the guesses above |
| Value to a salon already sending them | about $0 extra | guess |
| Price you could charge | about $10 per salon per month | based on GoReminders |
| Revenue at 100 paying salons | about $1,000 a month | arithmetic |
| Texting cost per salon per month | $4–8 | guess |
| Monthly churn | 4%, so 4 new salons a month just to hold 100 | guess |
| Time to first live result | 2–6 weeks | guess |

US senders on ordinary local numbers also have to [register before texting](https://www.twilio.com/docs/messaging/compliance/a2p-10dlc.md). The value could be real for a salon with no reminders, but the price is capped and the margin is thin.

## Pre-mortem: why it is dead in November 2027
1. Salons you approached already got reminders from their booking software.
2. Those without it would not add a separate tool or enter appointments twice.
3. Winning each salon cost more time than $10 a month repays, and some left for an all-in-one suite.

## Cheapest test
This would only justify reopening a narrower version. Between now and **Sunday 6 December 2026**, visit or call 20 independent salons and ask:
- How do you book, and does a reminder go out automatically?
- How many no-shows did you have last week? Check the diary if they will let you.
- If no reminder goes out, will you pay $10 now for a month of reminders you could even send by hand?

**Pass:** at least 5 of the 20 have no automated reminder and a no-show most weeks, and at least 3 of those pay. **Fail:** anything less, and you drop the narrower version on 6 December too. Both thresholds are my judgement, not a benchmark.

## Open questions that could change the verdict
- Is there a specific kind of salon, or a country, where existing tools do not send reminders, or texts are unaffordable or the wrong channel?
- What would yours do that Square, Vagaro or GoReminders do not?
- Do you have direct access to salons, such as a salon you work in or an owners' network?
- Did the months of work produce something salons have used or paid for? If so, describe it, because it could change the verdict.

**Sources**
- [Square reminders](https://squareup.com/us/en/appointments/features/reminders)
- [Vagaro pricing](https://www.vagaro.com/pro/pricing)
- [SchedulingKit salon reminder comparison](https://schedulingkit.com/hub/scheduling/best-appointment-reminder-software-for-salons)
- [GoReminders pricing](https://goreminders.com/pricing)
- [Apptoto pricing](https://www.apptoto.com/pricing)
- [Cochrane review of messaging reminders](https://pubmed.ncbi.nlm.nih.gov/24310741/)
- [Salon Today on the Booksy survey](https://www.salontoday.com/news/no-shows-does-your-city-have-a-high-rate)
- [Booksy no-show protection](https://biz.booksy.com/features/no-show-protection)
- [Twilio 10DLC registration](https://www.twilio.com/docs/messaging/compliance/a2p-10dlc.md)

---

Left out of the brief:
- "I've been working on it"
