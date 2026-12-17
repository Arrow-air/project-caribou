"""Run with python3 -B -m unittest from the layout directory. No CAD runtime required."""
from collections import Counter
import csv
import unittest

import layout


class LayoutTest(unittest.TestCase):
    def test_coverage(self):
        with layout.CSV.open(encoding="utf-8", newline="") as source:
            rows = list(csv.DictReader(source))
        self.assertEqual(Counter(row["section"] for row in rows), {
            "propulsion": 42, "power": 11, "avionics": 1, "sensors": 5,
            "harness": 174, "fasteners": 1222, "longshot": 1,
        })
        self.assertEqual(len({(r["kind"], r["index"]) for r in rows}), len(rows))

    def test_overview(self):
        steps = layout.layout(layout.DEFAULT)
        self.assertEqual({s["command"] for s in steps}, {
            "component.create", "component.activate", "solid.box", "solid.cylinder",
        })
        names = [s["params"]["body_name"] for s in steps if "body_name" in s["params"]]
        self.assertEqual(len(names), 36)
        self.assertEqual(len(set(names)), 36)
        self.assertTrue(all(n.startswith("REF ") for n in names))
        self.assertEqual(sum(n.startswith("REF battery ") for n in names), 5)
        self.assertEqual(sum(n.startswith("REF rotor ") for n in names), 6)

    def test_detail_ranges(self):
        for layer, count in (("fasteners", 1222), ("harness", 174)):
            names = []
            for start in range(1, count + 1, 60):
                for step in layout.layout([layer], start, 60):
                    if step["command"] == "solid.box":
                        names.append(step["params"]["body_name"])
            self.assertEqual(len(names), count)
            self.assertEqual(len(set(names)), count)
            with self.assertRaises(ValueError):
                layout.layout([layer], count + 1, 60)


if __name__ == "__main__":
    unittest.main()
