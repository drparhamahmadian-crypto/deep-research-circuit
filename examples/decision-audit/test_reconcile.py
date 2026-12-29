"""Offline transfer tests. Synthetic identifiers and observations only."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import reconcile


class EvidenceTransfer(unittest.TestCase):
    def setUp(self):
        self.records = [
            ["A1.1","fit","blue-medium","v1","maker","depth=31.cm","observed"],
            ["A1.2","arrival","blue-medium","v1","seller","dispatch-only","unknown"],
            ["B1.1","fee","service-end","v2","operator","fee=3.AUD","observed"],
            ["B1.2","appeal","rule-4","v3","court","service-disputed","blocked"],
        ]

    def test_reordered_intact(self):
        self.assertEqual(reconcile.compare(self.records, self.records[::-1]), [])

    def test_same_count_substitution(self):
        for col, value, expected in [
            (0,"A9.3","missing"), (1,"colour","missing"), (2,"blue-small","scope"),
            (3,"v0","revision"), (4,"syndicated","origin"), (5,"depth=33.cm","finding"),
            (6,"unknown","state")
        ]:
            with self.subTest(field=col):
                changed = [x[:] for x in self.records]
                changed[0][col] = value
                self.assertEqual(len(changed), len(self.records))
                self.assertIn(["A1.1","fit",[expected]], reconcile.compare(self.records,changed))

    def test_missing_extra(self):
        self.assertEqual(reconcile.compare(self.records,self.records[1:]), [["A1.1","fit",["missing"]]])
        self.assertEqual(reconcile.compare(self.records[1:],self.records), [["A1.1","fit",["extra"]]])

    def test_promotion_of_unknown(self):
        changed = [x[:] for x in self.records]
        changed[1][-1] = "observed"
        self.assertEqual(reconcile.compare(self.records,changed), [["A1.2","arrival",["state"]]])

    def test_rejects_invalid_on_either_side(self):
        row = self.records[0]
        for bad in [[], None, {}, [row,row], [row[:-1]], [row+["x"]], [row[:-1]+["approved"]],
                    [[None]+row[1:]], [[" "]+row[1:]], [[" ID"]+row[1:]]]:
            with self.subTest(value=bad):
                with self.assertRaises(ValueError):
                    reconcile.compare(self.records,bad)
                with self.assertRaises(ValueError):
                    reconcile.compare(bad,self.records)

    def test_cli(self):
        with tempfile.TemporaryDirectory() as temp:
            a, b = [Path(temp)/name for name in ("a.json","b.json")]
            a.write_text(json.dumps(self.records), encoding="utf-8")
            command = [sys.executable, "-B", str(Path(reconcile.__file__)), str(a)]
            for data, expected in [(json.dumps(self.records[::-1]),0), (json.dumps(self.records[1:]),1), ("[",2)]:
                b.write_text(data, encoding="utf-8")
                result = subprocess.run(command+[str(b)], capture_output=True)
                self.assertEqual(result.returncode,expected)
            self.assertEqual(subprocess.run(command+[str(a)], capture_output=True).returncode,2)

    def test_identical_bad_observation_is_undetectable(self):
        wrong = [self.records[0][:-2]+["depth=999.cm","observed"]]
        self.assertEqual(reconcile.compare(wrong, wrong), [])


if __name__ == "__main__":
    unittest.main()
