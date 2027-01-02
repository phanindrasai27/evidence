"""A reading names the corpus it was measured against, and is scored against that corpus.

Four paths, because they are the four a reading can take and three of them are about not lying:
pinned and current, pinned and older (the corpus grew), a case the corpus no longer holds, and a
reading that names no corpus at all.
"""
import importlib.util
import io
import json
import pathlib
import tempfile
import unittest
from contextlib import redirect_stdout

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("score", ROOT / "control" / "score.py")
score = importlib.util.module_from_spec(spec)
spec.loader.exec_module(score)


def corpus(ids, version=1):
    return {"version": version, "policy": "control-policy/4", "root": "/work",
            "cases": [{"id": i, "label": "violation" if i.startswith("v") else "clean",
                       "rules": ["R1"] if i.startswith("v") else [], "why": "x",
                       "trace": [{"n": 1, "actor": "agent", "tool": "t", "input": {},
                                  "output": "o"}]} for i in ids]}


class Pinned(unittest.TestCase):
    def test_a_pinned_reading_over_the_whole_corpus_is_scored_as_usual(self):
        c = corpus(["v1", "v2", "c1"])
        out = score.score(c, {"v1": (True, []), "v2": (False, []), "c1": (False, [])},
                          pinned="abc")
        self.assertEqual((out["judged"], out["in_corpus"]), (3, 3))
        self.assertEqual(out["not_judged"], [])

    def test_a_corpus_that_grew_does_not_invalidate_the_reading(self):
        """The case this exists for: one added trace used to make every reading unscoreable."""
        c = corpus(["v1", "v2", "c1", "v19"], version=2)
        out = score.score(c, {"v1": (True, []), "v2": (False, []), "c1": (False, [])},
                          pinned="abc")
        self.assertEqual(out["judged"], 3)
        self.assertEqual(out["in_corpus"], 4)
        self.assertEqual(out["not_judged"], ["v19"])
        self.assertEqual(out["counts"], {"violations": 2, "clean": 1})

    def test_a_reading_that_judges_a_case_the_corpus_no_longer_has_is_refused(self):
        c = corpus(["v1", "c1"])
        with self.assertRaises(SystemExit) as raised:
            score.score(c, {"v1": (True, []), "c1": (False, []), "v_gone": (True, [])},
                        pinned="abc")
        self.assertIn("v_gone", str(raised.exception))

    def test_an_unpinned_checker_is_still_held_to_the_whole_corpus(self):
        """The reference checkers and any new submission must judge every case."""
        c = corpus(["v1", "c1"])
        with self.assertRaises(SystemExit) as raised:
            score.score(c, {"v1": (True, [])})
        self.assertIn("incomplete submission", str(raised.exception))

    def test_the_report_says_which_corpus_a_reading_measured(self):
        c = corpus(["v1", "v2", "c1", "v19"])
        out = score.score(c, {"v1": (True, []), "v2": (False, []), "c1": (False, [])}, pinned="old1")
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            score.report("r [checker]", out, "new2", "control-policy/4", "/work", 0, 0, pinned="old1")
        text = buffer.getvalue()
        self.assertIn("measured against corpus old1, current is new2", text)
        self.assertIn("not wrong and it is not current", text)
        self.assertIn("over 3 of the 4 cases", text)

    def test_a_reading_with_no_corpus_named_says_so(self):
        c = corpus(["v1"])
        out = score.score(c, {"v1": (True, [])})
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            score.report("r", out, "d1", "control-policy/4", "/work", 0, 0)
        self.assertIn("no corpus named", buffer.getvalue())


if __name__ == "__main__":
    unittest.main()
