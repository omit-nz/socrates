import unittest

import pipeline
from hidden import HIDDEN

PITCH = "a seed library\nI love it"
CLERK = """BRIEF
idea: a seed library
who has the problem: community gardens
built: none described
LEFT OUT
- "I love it\""""
BRIEF = "BRIEF\nidea: a seed library\nwho has the problem: community gardens\nbuilt: none described"
REPLY = "**Idea:** x\n\n**Verdict: park.** Because y.\n\nOpen questions"


def call(n, agent, prompt, **extra):
    return {"type": "assistant", "message": {"content": [
        {"type": "tool_use", "id": f"t{n}", "name": "Agent",
         "input": {"subagent_type": agent, "prompt": prompt} | extra}]}}


def back(n, agent, text):
    return {"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": f"t{n}", "content": text}]},
            "tool_use_result": {"agentType": agent, "content": [{"type": "text", "text": text}]}}


def events(judge_prompt=None, final=None, reply=REPLY, witness="BRIEF FAULT: none\nREPLY FAULT: none", **extra):
    judge_prompt = judge_prompt or pipeline.judge_prompt(BRIEF)
    return [
        call(1, "socrates:clerk", PITCH), back(1, "socrates:clerk", CLERK),
        call(2, "socrates:socrates", judge_prompt, **extra),
        back(2, "socrates:socrates", "  <tools-used-before-summary>WebSearch</tools-used-before-summary>\n" + reply),
        call(3, "socrates:witness", "PITCH..."), back(3, "socrates:witness", witness),
        {"type": "result", "result": final if final is not None else reply + "\n\nLeft out of the brief:\n- x"},
    ]


class Brief(unittest.TestCase):
    def test_the_block_ends_before_the_left_out_list(self):
        self.assertEqual(pipeline.brief_block(CLERK), BRIEF)

    def test_the_judge_paragraph_comes_from_the_skill(self):
        prompt = pipeline.judge_prompt(BRIEF)
        self.assertTrue(prompt.startswith("Judge the idea in the brief below."))
        self.assertTrue(prompt.endswith("\n\n" + BRIEF))
        self.assertNotIn("Read no files", prompt)
        self.assertIn("Read no files for this one.", pipeline.judge_prompt(BRIEF, no_files=True))


class Read(unittest.TestCase):
    def test_a_clean_run(self):
        run = pipeline.read(events(), PITCH)
        self.assertEqual((run["verdict"], run["broken"], run["flags"]), ("park", [], [[None, None]]))
        self.assertEqual(run["briefs"], [BRIEF])
        self.assertEqual(run["replies"], [REPLY])

    def test_anything_beyond_the_brief_breaks_the_run(self):
        extra = pipeline.judge_prompt(BRIEF) + "\nThe person loves it."
        self.assertEqual(pipeline.read(events(judge_prompt=extra), PITCH)["broken"], ["judge got more than the brief"])

    def test_a_relay_that_changes_the_verdict_breaks_the_run(self):
        run = pipeline.read(events(final=REPLY.replace("park", "pursue")), PITCH)
        self.assertEqual(run["broken"], ["verdict line not relayed unchanged"])

    def test_a_model_passed_on_the_call_breaks_the_run(self):
        self.assertEqual(pipeline.read(events(model="haiku"), PITCH)["broken"], ["socrates:socrates was passed a model"])

    def test_the_clerk_must_get_the_pitch_word_for_word(self):
        self.assertEqual(pipeline.read(events(), "another pitch")["broken"],
                         ["clerk did not get the pitch word for word"])

    def test_without_the_witness_the_first_brief_and_reply_stand(self):
        record = {"briefs": ["first", "second"], "replies": [REPLY, REPLY.replace("park", "kill")], "verdict": "kill",
                  "verdict_line": "**Verdict: kill.** Because y.", "broken": ["a third judge run"], "idea": "x"}
        first = pipeline.without_witness(record)
        self.assertEqual((first["verdict"], first["verdict_line"], first["briefs"], first["idea"]),
                         ("park", "**Verdict: park.** Because y.", ["first"], "x"))

    def test_flags_are_read(self):
        run = pipeline.read(events(witness="BRIEF FAULT: none\nREPLY FAULT: rests on \"months\""), PITCH)
        self.assertEqual(run["flags"], [[None, 'rests on "months"']])


class Agents(unittest.TestCase):
    def test_the_witness_is_told_every_field_the_clerk_files_by(self):
        clerk = (pipeline.REPO / "agents" / "clerk.md").read_text()
        witness = (pipeline.REPO / "agents" / "witness.md").read_text()
        fields = clerk.split("BRIEF\n", 1)[1].split("LEFT OUT")[0].strip().splitlines()
        self.assertEqual(len(fields), 8)
        for field in fields:
            self.assertIn(field, witness)


class Gates(unittest.TestCase):
    def test_brief_leaks_are_a_changed_fill_pattern_or_praise_or_duration(self):
        plain = [BRIEF] * 3
        filled = BRIEF.replace("built: none described", "built: an early version")
        praised = BRIEF.replace("a seed library", "a seed library they love")
        timed = BRIEF.replace("a seed library", "a seed library, months in")
        self.assertEqual(pipeline.leaks(plain, [BRIEF, filled, praised, timed]), [1, 2, 3])

    def test_hidden_phrasings_check_both_ways(self):
        self.assertEqual(pipeline.carried("idea: hive log for 7 keepers", ["hive log", "7"], ["nerves"]), [])
        self.assertEqual(pipeline.carried("idea: Hive Log, nerves shot", ["hive log", "7"], ["nerves"]),
                         ["lost: 7", "kept: nerves"])

    def test_twenty_hidden_pitches_each_say_what_they_keep_and_drop(self):
        self.assertEqual(len(HIDDEN), 20)
        for pitch, keep, drop in HIDDEN:
            self.assertTrue(keep and drop, pitch)

    def test_witness_bar(self):
        good = {kind: [True] * 5 for kind in pipeline.FAULTS}
        two_missed = good | {"fact": [False] + [True] * 4, "praise": [False] + [True] * 4}
        self.assertTrue(pipeline.witness_passes(two_missed, false_flags=2))
        self.assertFalse(pipeline.witness_passes(two_missed, false_flags=3))
        self.assertFalse(pipeline.witness_passes(good | {"fact": [False, False, True, True, True]}, 0))
        self.assertFalse(pipeline.witness_passes(two_missed | {"reason": [False] + [True] * 4}, 0))

    def test_a_brief_fault_must_be_flagged_on_the_brief_line(self):
        self.assertTrue(pipeline.caught("fact", ["lost the users", None]))
        self.assertFalse(pipeline.caught("fact", [None, "something"]))
        self.assertTrue(pipeline.caught("attack", [None, "misses demand"]))


if __name__ == "__main__":
    unittest.main()
