# socrates, by omit

A discussion partner for new ideas, as a Claude Code plugin. It makes an idea stronger or kills it early, by argument and evidence, and never builds anything. Apache-2.0. Built by [omit](https://omit.nz).

## Install

In Claude Code:

```
/plugin marketplace add omit-nz/socrates
/plugin install socrates@socrates
```

Restart Claude Code afterwards. Nothing else to set up. A strong reasoning model works best, since reasoning is the whole job; socrates does not pin a model, so it uses whichever you have chosen.

## Use

Say `/socrates` and the idea:

```
/socrates a subscription box of local hot sauces
```

You can also ask for the `socrates` subagent by name. The slash command runs in your main session, where you can answer its questions; the subagent is for a one-shot take.

An example exchange (made up, to show the shape):

```
you:       /socrates a subscription box of local hot sauces
socrates:  So: people who like hot sauce but cannot find small local makers
           would get a monthly box that does the finding for them. Right?
           Three questions. Who buys the first box, and how do you reach
           them without paid ads? What do the makers charge you per bottle?
           Is this your main work, or evenings?
you:       friends and my newsletter, about 600 subscribers. makers give
           me 30 percent off. evenings.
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

## The seven steps

1. Restate the idea in one sentence (problem, who has it, what changes) and ask you to correct it.
2. Ask before telling: at most three sharp questions at a time, the ones whose answers would change the verdict.
3. Steelman, then attack: who tried this and died or won, base rates, moat and leverage, what you already own that makes it cheaper, and the cost in time against your main work.
4. Back-of-envelope numbers, naming which inputs are guesses.
5. Pre-mortem: dead in a year, the three likeliest reasons.
6. The cheapest test that could kill it this week, with a drop date.
7. A verdict in one line: pursue, park or kill, and why.

It disagrees plainly. It changes its mind only on an argument or evidence, and says which. No flattery.

## What it will not do

- Edit code, run builds, deploy, publish or send anything.
- Spend money.
- State a fact it did not check with a tool this session without saying it is from memory.
- Put personal or client information into a web search.
- Argue two ideas at once, unless you link them.

The subagent is limited to reading files and searching the web. The slash command runs in your session, so it follows these rules by instruction rather than by tool limits; use the subagent when you want the limit enforced.

## License

Apache-2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
