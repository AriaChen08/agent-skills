import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'skills/whole-person-companion/scripts/chapters.py'
spec = importlib.util.spec_from_file_location('chapters', SCRIPT)
chapters = importlib.util.module_from_spec(spec)
spec.loader.exec_module(chapters)


class ChapterLookup(unittest.TestCase):
    def test_coverage_and_unique_links(self):
        sections = chapters.find('')
        self.assertEqual(len(sections), len({s[3] for s in sections}))
        self.assertTrue(all(s[3].startswith('https://') for s in sections))
        for book, total in zip(chapters.BOOKS, (12, 40, 71, 80, 129, 70, 59, 14)):
            self.assertEqual(len(chapters.find('', book)), total)

    def test_edition_does_not_fill_gap(self):
        current = chapters.find('镁', 'Nutrition2e')[0]
        prior = chapters.find('镁', 'Nutrition2020')[0]
        self.assertFalse(current[4])
        self.assertTrue(prior[4])
        self.assertNotEqual(current[3], prior[3])

    def test_routes(self):
        for query, part in [('力矩', 'torques'), ('训练量', 'training-volume'),
                            ('补水', 'electrolyte-needs'), ('睡眠', '11-2-sleep'),
                            ('运动营养', 'sports-nutrition'), ('血氧', 'transport-of-gases')]:
            self.assertIn(part, chapters.find(query)[0][3])

    def test_nutrition_sources(self):
        rows = list(chapters.nutrition_sources(""))
        self.assertEqual([r[0] for r in rows], ["N%d" % i for i in range(7, 14)])
        for _, source, scope in rows:
            self.assertIn("https://", source)
            self.assertTrue(scope)
        for query, expected in [
            ("熟米饭按熟重算吗", ["N7"]), ("DRIs", ["N8"]),
            ("issn", ["N9", "N10"]), ("供能不足 RED-S", ["N11"]),
            ("减脂保肌", ["N10", "N12"]), ("曲奇解馋", ["N13"]),
            ("training", []), ("N10", ["N10"]),
        ]:
            self.assertEqual([r[0] for r in chapters.nutrition_sources(query)], expected)

    def test_unknown_topic(self):
        self.assertEqual(chapters.find('无关字符'), [])
