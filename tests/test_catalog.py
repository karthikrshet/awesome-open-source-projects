import datetime as dt
import io
import sys
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import catalog  # noqa: E402

GOOD = {
    "repo": "asha/Tiny-Tool",
    "description": "Renames a folder of photos by the date they were taken.",
    "category": "developer-tools",
    "added_by": "asha",
    "looking_for": ["testers"],
}
README = "a\n<!-- count:start --><!-- count:end -->\n<!-- maintainer:start --><!-- maintainer:end -->\n<!-- community:start --><!-- community:end -->\nz\n"


def problems(name="asha--tiny-tool.json", **changes):
    return catalog.check_entry(name, {**GOOD, **changes})


class Entry(unittest.TestCase):
    def test_a_good_entry_passes(self):
        self.assertEqual(problems(), [])

    def test_wrong_values_are_reported_without_a_crash(self):
        for changes in (
            {"repo": "https://github.com/asha/tiny-tool"},
            {"repo": 5},
            {"description": "Too short."},
            {"description": "x" * 160 + "."},
            {"description": "Renames a folder of photos by date without a period"},
            {"description": "The best tool to rename a folder of photos."},
            {"description": "Renames photos, see [here](https://evil.example) for more."},
            {"description": "Renames photos <img src=x> in a folder you choose."},
            {"description": "Renames photos in a folder.\n## New heading in the list."},
            {"description": None},
            {"category": "tools"},
            {"category": []},
            {"added_by": "@asha"},
            {"looking_for": ["money"]},
            {"looking_for": "testers"},
            {"looking_for": [["testers"]]},
            {"looking_for": ["testers", "testers"]},
            {"website": "https://example.com"},
        ):
            with self.subTest(changes):
                self.assertTrue(problems(**changes))

    def test_file_name_must_match(self):
        self.assertIn("asha--tiny-tool.json", problems(name="tool.json")[0])

    def test_not_an_object(self):
        self.assertTrue(catalog.check_entry("a.json", []))


class Online(unittest.TestCase):
    INFO = {"full_name": "asha/Tiny-Tool", "archived": False, "fork": False, "license": {"spdx_id": "MIT"}, "pushed_at": "2026-12-01T00:00:00Z"}
    TODAY = dt.date(2027, 1, 1)

    def test_good(self):
        self.assertEqual(catalog.check_online(GOOD, self.INFO, self.TODAY), [])

    def test_bad(self):
        self.assertTrue(catalog.check_online(GOOD, None, self.TODAY))
        for change in ({"archived": True}, {"fork": True}, {"license": None}, {"pushed_at": "2024-01-01T00:00:00Z"}, {"full_name": "asha/new"}):
            with self.subTest(change):
                self.assertEqual(len(catalog.check_online(GOOD, {**self.INFO, **change}, self.TODAY)), 1)


class Build(unittest.TestCase):
    OWN = {**GOOD, "repo": "karthikrshet/ekam", "looking_for": []}

    def test_each_project_lands_in_its_section(self):
        text = catalog.build([GOOD, self.OWN], README)
        own, community = text.split("<!-- community:start -->")
        self.assertIn("[ekam](https://github.com/karthikrshet/ekam)", own)
        self.assertIn("[Tiny-Tool](https://github.com/asha/Tiny-Tool)", community)
        self.assertIn("By [asha](https://github.com/asha). **Looking for:** testers.", community)
        self.assertIn("**2 open source projects**, 1 from the community.", own)

    def test_building_twice_changes_nothing(self):
        once = catalog.build([GOOD, self.OWN], README)
        self.assertEqual(catalog.build([GOOD, self.OWN], once), once)

    def test_empty_community_section_invites(self):
        self.assertIn("be the first", catalog.build([self.OWN], README))

    def test_real_files_are_valid(self):
        entries, found = catalog.load(catalog.ROOT)
        self.assertEqual(found, [])
        self.assertTrue(entries)


class Fetch(unittest.TestCase):
    def fetch(self, *answers):
        with mock.patch.object(catalog.urllib.request, "urlopen", side_effect=answers) as opened, mock.patch.object(catalog.time, "sleep"):
            try:
                return catalog.fetch("asha/one"), opened.call_count
            except urllib.error.HTTPError as error:
                return error.code, opened.call_count

    def error(self, code):
        return urllib.error.HTTPError("https://api.github.com", code, "", {}, None)

    def test_a_short_problem_is_tried_again(self):
        self.assertEqual(self.fetch(self.error(503), urllib.error.URLError("reset"), io.BytesIO(b"{}")), ({}, 3))

    def test_it_stops_at_the_end(self):
        self.assertEqual(self.fetch(*[self.error(503)] * 9), (503, 4))

    def test_other_errors_are_not_tried_again(self):
        self.assertEqual(self.fetch(self.error(404)), (None, 1))
        self.assertEqual(self.fetch(self.error(403)), (403, 1))


if __name__ == "__main__":
    unittest.main()
