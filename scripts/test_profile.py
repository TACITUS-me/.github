import unittest
from check_profile import check_links, check_local, drift, portfolio, public_projects


class PortfolioTest(unittest.TestCase):
    def test_current_directory(self):
        self.assertIn("tacitus-me/.github", check_local())

    def test_cap_counts_organization(self):
        self.assertRaises(ValueError, portfolio, ["TACITUS-me/.github"] + [f"sargonxg/r{i}" for i in range(7)])
        self.assertRaises(ValueError, portfolio, ["sargonxg/r1"])

    def test_identity(self):
        for other in ["TACITUS-me/.GITHUB", "elsewhere/r", "sargonxg/Poetry-I-Like", "sargonxg/a/b", "sargonxg/.."]:
            with self.subTest(other=other):
                self.assertRaises(ValueError, portfolio, ["TACITUS-me/.github", other])

    def test_directory_rejects_other_targets_and_missing_projects(self):
        names = portfolio(["TACITUS-me/.github", "sargonxg/Reader"])
        self.assertRaises(ValueError, check_links, names, "https://github.com/sargonxg/extra")
        self.assertRaises(ValueError, check_links, names, "https://github.com/sargonxg/reader", True)

    def test_archiving_does_not_hide_a_repository(self):
        names = portfolio(["TACITUS-me/.github", "sargonxg/Reader"])
        def row(name, archived=False, private=False):
            return dict(full_name=name, archived=archived, private=private)
        clean = [row("TACITUS-me/.github"), row("sargonxg/reader"), row("sargonxg/sargonxg"),
                 row("sargonxg/Baroque-music-room"), row("sargonxg/Poetry-I-Like")]
        self.assertEqual(drift(names, clean), (2, [], [], []))
        self.assertEqual(drift(names, [row("TACITUS-me/.github", True), row("sargonxg/reader", private=True),
                                       row("sargonxg/legacy", True)]),
                         (2, ["sargonxg/reader"], ["tacitus-me/.github"], ["sargonxg/legacy"]))

    def test_pagination_and_public_filter(self):
        seen = []
        def fetch(url):
            seen.append(url)
            if "users/" in url and url.endswith("page=1"):
                return [dict(full_name=f"sargonxg/repo{i}", private=False) for i in range(100)]
            if "orgs/" in url:
                return [dict(full_name="TACITUS-me/.github", private=False)]
            return [dict(full_name="sargonxg/final", private=False), dict(full_name="sargonxg/x", private=True)]
        self.assertEqual(len(list(public_projects(fetch))), 102)
        self.assertEqual(len(seen), 3)
