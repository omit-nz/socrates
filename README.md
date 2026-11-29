# socrates

**your ai says your idea is great. socrates asks how it dies.**

you tell your ai about the idea you had at 11pm. it says great idea, here's a plan, want me to set up the repo? three weekends later you find out nobody wanted it.

that habit is measured. in a 2023 anthropic study, five assistants (claude 1.3 and 2, gpt-3.5 and gpt-4, llama 2) gave feedback on the same arguments, poems and maths. when the user added "i wrote this" or "i really like it", the feedback got kinder, though the text hadn't changed ([sharma et al., 2023](https://arxiv.org/abs/2310.13548)).

socrates is a devil's advocate for claude code. it puts your idea in one sentence, asks at most three questions at a time, the ones whose answers would change the verdict, makes the best case for the idea, then attacks it: who tried this and died, the base rates, the numbers on the back of an envelope, the three likeliest ways it's dead in a year. it ends with the cheapest test that could kill it this week, and one line: pursue, park or kill.

it's told never to build anything: no code, no deploys, no spending. the subagent version can't edit, build, deploy or spend, because its only tools read files and search the web.

free and open source under apache-2.0, made by [omit](https://omit.nz/?utm_source=github&utm_medium=readme&utm_campaign=socrates).

## install

in claude code:

```
/plugin marketplace add omit-nz/socrates
/plugin install socrates@socrates
```

if `/socrates` or `/socrates:reset` doesn't show up straight away, run `/reload-plugins`, or restart claude code. there's nothing to set up. socrates runs on whichever model you've chosen and on your own claude usage, like any other prompt. reasoning is the whole job, so pick the most capable model on your plan. to remove it, run `claude plugin uninstall socrates` in a terminal, and `claude plugin marketplace remove socrates` to drop the marketplace too.

## use it

```
/socrates a subscription box of local hot sauces
```

the `/socrates` slash command is a conversation in your session: answer its questions, push back, and it argues on until the verdict. for a one-shot take, ask claude to hand your idea to the `socrates` subagent. it reads your files, searches the web, and comes back with its verdict.

for a verdict on the facts in your pitch, type `/socrates:judge <your pitch>`. a clerk cuts the pitch down to what can be checked, leaving out praise, time spent, urgency and work you mention but don't describe, and shows you what it left out. the `socrates` subagent judges that brief. a witness then checks the brief and the reply, and can ask for one second try. what you've built counts once you describe it: what exists, who uses it, what it earns.

what it doesn't promise: the three steps and their order are instructions to your session, which nothing enforces. the judge can still read your files and your CLAUDE.md. asking claude for the `socrates` subagent directly skips the clerk and the witness. in testing the witness also flagged some runs that were fine, which costs a second run. it needs claude code 2.1.271 or later. [how it was tested](tests/flattery/README.md).

when you're done with an idea, type `/socrates:reset`. it asks whether to park or drop it, notes the outcome, and then tells you to type /clear (unless your setup defines a reset).

a made-up exchange, to show the shape:

```
you:       /socrates a subscription box of local hot sauces
socrates:  So: people who like hot sauce but cannot find small local makers
           would get a monthly box that does the finding for them. Right?
           Three questions. Who buys the first box? What do the makers
           charge you per bottle? How many hours a week can you give it?
you:       friends and my newsletter, about 600 subscribers. makers give
           me 30 percent off. one evening a week.
socrates:  Steelman: curation is a real job, and you already hold an
           audience. Attack: subscription boxes churn hard, and a 30 percent
           margin pays for shipping and not much else. [searches for
           failed and surviving food boxes, names sources]. Guesses in my
           numbers: 3 percent of 600 will convert, about 18 boxes, and
           that is one evening a month of packing for a small margin.
           Pre-mortem: churn, shipping cost, makers selling direct.
           Cheapest test: pre-sell 20 boxes to the newsletter by Friday.
           Under 10 sold, drop it on Sunday.
           Verdict: park. Run the pre-sale first; build nothing before it.
```

## what you get, in seven steps

this is the slash command. the subagent runs the same steps in one go: it states its assumptions instead of asking, and ends with the questions whose answers would change its verdict.

1. **your idea in one sentence.** the problem, who has it, what changes for them. you correct it before anything else happens.
2. **three sharp questions at a time, at most.** only the ones whose answers would change the verdict, and none that lead you to an answer.
3. **a steelman, then the attack.** who has tried this and died or won, searched with the sources named. base rates for this kind of bet. what stops someone copying it. what you already own (skills, code, an audience, contacts, tools) that makes it cheaper. what it costs in time against your main work.
4. **back-of-envelope numbers.** buyers or users, price or value, cost to build and run, time to first result, with every guess marked as a guess.
5. **a pre-mortem.** it's dead in a year. here are the three likeliest reasons.
6. **the cheapest kill test.** one test you can run this week, and a drop date: the day you drop the idea if the test fails.
7. **a one-line verdict.** pursue, park or kill, and why.

## how it argues

- it disagrees plainly and doesn't flatter.
- it's told to change its mind only on an argument or evidence, and to say which one moved it. the subagent doesn't always manage that: [in testing](tests/flattery/README.md), adding that you'd worked on an idea for months still turned some of its kills into parks, more often on newer ideas than on the ones its wording was written after.
- it checks facts about the market, a product or your files with a tool in your session, or says it's going from memory.

## what it's told never to do

- edit code, run builds, deploy, publish or send messages
- spend money
- put your name, your clients' names or anything private into a web search. it searches the shape of the idea.
- argue two ideas at once, unless you link them
- build the thing you're arguing about. if you ask, it says that's not its job and stops at the verdict.

the subagent can't edit, build, deploy or spend at all: its tools read files and search the web, and its only way out is fetching web pages. what goes into a search it keeps by instruction. the slash command runs in your session with your tools, so it keeps every rule by instruction. when you want the limits enforced, use the subagent.

## when to reach for it

- before a side project, a small business or a startup idea takes your evenings
- when you want to validate a business idea and the ai you asked called it brilliant
- as a devil's advocate for a new feature, a price change or a change of plan
- to run a pre-mortem before a project starts
- when you'd rather kill an idea on a tuesday than in month six

## questions

**why not just tell claude to be critical?**
you can. socrates gives it a method it has to finish, from a restatement you correct to a kill test with a drop date, so the argument ends in a decision you can act on.

**is it an idea validation tool?**
it's a sparring partner for idea validation. it finds who tried your idea before, does the rough numbers, and gives you the cheapest test that could prove it wrong. running the test is up to you.

**why "socrates"?**
in plato's dialogues, socrates questions what people claim to know, and the claims usually fall apart ([stanford encyclopedia of philosophy](https://plato.stanford.edu/entries/socrates/)). this plugin puts your idea through the same questioning.

**what's a steelman?**
the strongest honest version of your idea. socrates builds it before the attack, so the attack lands on your idea at its best.

**does it need web search?**
it uses whatever web search tool your session has and names its sources. when it can't check something, it says the fact is from memory.

**is it a skill or a subagent?**
both. the plugin ships a claude code skill you run as the `/socrates` slash command, a `/socrates:judge` skill for a one-shot verdict, and a `socrates` subagent with read and web search tools only.

## made by omit

omit is a product studio in new zealand. more at [omit.nz](https://omit.nz/?utm_source=github&utm_medium=readme&utm_campaign=socrates).

## license

apache-2.0. see [license](LICENSE) and [notice](NOTICE).
