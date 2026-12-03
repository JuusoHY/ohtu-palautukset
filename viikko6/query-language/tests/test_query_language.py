"""Viikon 6 tehtavien 3-7 yksikkotestit."""

import unittest

from player import Player
from matchers import (
    All, And, Not, Or, PlaysIn, HasAtLeast, HasFewerThan
)
from query_builder import QueryBuilder
from query_parser import parse


class TestQueryLanguage(unittest.TestCase):
    def setUp(self):
        self.players = [
            Player("Alexis Lafreniere", "NYR", 17, 28),
            Player("Jonny Brodzinski", "NYR", 12, 7),
            Player("Adam Fox", "NYR", 10, 51),
            Player("NYR nolla", "NYR", 0, 0),
            Player("NYR yksi", "NYR", 1, 10),
            Player("NYR kaksikymmenta", "NYR", 20, 0),
            Player("Egor Zamula", "PHI", 3, 12),
            Player("PHI muu", "PHI", 4, 4),
            Player("Connor McDavid", "EDM", 26, 74),
            Player("EDM muu", "EDM", 2, 3),
        ]

    def selected(self, matcher):
        return [
            player.name
            for player in self.players
            if matcher.test(player)
        ]

    def test_parse_atomic_conditions(self):
        cases = [
            ("team = NYR", [
                "Alexis Lafreniere",
                "Jonny Brodzinski",
                "Adam Fox",
                "NYR nolla",
                "NYR yksi",
                "NYR kaksikymmenta",
            ]),
            ("goals >= 10", [
                "Alexis Lafreniere",
                "Jonny Brodzinski",
                "Adam Fox",
                "NYR kaksikymmenta",
                "Connor McDavid",
            ]),
            ("assists >= 10", [
                "Alexis Lafreniere",
                "Adam Fox",
                "NYR yksi",
                "Egor Zamula",
                "Connor McDavid",
            ]),
            ("points >= 50", [
                "Adam Fox",
                "Connor McDavid",
            ]),
            ("goals < 10", [
                "NYR nolla",
                "NYR yksi",
                "Egor Zamula",
                "PHI muu",
                "EDM muu",
            ]),
            ("assists < 10", [
                "Jonny Brodzinski",
                "NYR nolla",
                "NYR kaksikymmenta",
                "PHI muu",
                "EDM muu",
            ]),
            ("points < 50", [
                "Alexis Lafreniere",
                "Jonny Brodzinski",
                "NYR nolla",
                "NYR yksi",
                "NYR kaksikymmenta",
                "Egor Zamula",
                "PHI muu",
                "EDM muu",
            ]),
        ]

        for condition, expected in cases:
            with self.subTest(condition=condition):
                self.assertEqual(self.selected(parse(condition)), expected)

    def test_parse_rejects_invalid_atomic_conditions(self):
        invalid_queries = [
            "",
            "   ",
            None,
            42,
            "team >= NYR",
            "goals > 10",
            "points = 50",
            "unknown >= 10",
            "goals >= -1",
            "assists >= 1.5",
        ]

        for query in invalid_queries:
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse(query)

    def test_parse_and_returns_nyr_players_in_goals_range(self):
        matcher = parse(
            "team = NYR and goals >= 10 and goals < 20"
        )

        self.assertEqual(
            self.selected(matcher),
            [
                "Alexis Lafreniere",
                "Jonny Brodzinski",
                "Adam Fox",
            ]
        )

    def test_parse_rejects_malformed_and_conditions(self):
        for query in (
            "team = NYR and",
            "and goals >= 10",
            "team = NYR and and goals >= 10",
        ):
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse(query)

    def test_parse_or_with_and_precedence(self):
        matcher = parse(
            "team = NYR or goals >= 20 and assists >= 50"
        )

        self.assertEqual(
            self.selected(matcher),
            [
                "Alexis Lafreniere",
                "Jonny Brodzinski",
                "Adam Fox",
                "NYR nolla",
                "NYR yksi",
                "NYR kaksikymmenta",
                "Connor McDavid",
            ]
        )

    def test_parse_course_one_of_query(self):
        matcher = parse(
            "team = PHI and assists >= 10 and goals < 10 "
            "or team = EDM and points >= 50"
        )

        self.assertEqual(
            self.selected(matcher),
            ["Egor Zamula", "Connor McDavid"]
        )

    def test_parse_rejects_malformed_or_conditions(self):
        for query in (
            "or team = NYR",
            "team = NYR or",
            "team = NYR or or team = EDM",
        ):
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse(query)

    def test_all(self):
        self.assertEqual(
            len(self.selected(All())),
            len(self.players)
        )

    def test_not(self):
        matcher = And(
            Not(HasAtLeast(2, "goals")),
            PlaysIn("NYR")
        )
        self.assertEqual(
            self.selected(matcher),
            ["NYR nolla", "NYR yksi"]
        )

    def test_fewer_than_is_negation_of_has_at_least(self):
        negative = Not(HasAtLeast(2, "goals"))
        fewer = HasFewerThan(2, "goals")

        for player in self.players:
            self.assertEqual(
                negative.test(player),
                fewer.test(player)
            )

    def test_fewer_than_excludes_boundary(self):
        self.assertTrue(
            HasFewerThan(10, "goals").test(self.players[6])
        )
        self.assertFalse(
            HasFewerThan(10, "goals").test(self.players[2])
        )

    def test_or(self):
        matcher = Or(
            PlaysIn("PHI"),
            PlaysIn("EDM")
        )
        self.assertEqual(
            len(self.selected(matcher)),
            4
        )

    def test_empty_or(self):
        self.assertEqual(self.selected(Or()), [])

    def test_builder_without_conditions(self):
        self.assertEqual(
            len(self.selected(QueryBuilder().build())),
            len(self.players)
        )

    def test_builder_with_team(self):
        matcher = QueryBuilder().plays_in("PHI").build()
        self.assertEqual(
            len(self.selected(matcher)),
            2
        )

    def test_builder_and_chain(self):
        matcher = (
            QueryBuilder()
            .plays_in("NYR")
            .has_at_least(10, "goals")
            .has_fewer_than(20, "goals")
            .build()
        )

        self.assertEqual(
            self.selected(matcher),
            [
                "Alexis Lafreniere",
                "Jonny Brodzinski",
                "Adam Fox"
            ]
        )

    def test_one_of_with_shared_builder(self):
        query = QueryBuilder()

        matcher = (
            query
            .one_of(
                query
                .plays_in("PHI")
                .has_at_least(10, "assists")
                .has_fewer_than(10, "goals"),
                query
                .plays_in("EDM")
                .has_at_least(50, "points")
            )
            .build()
        )

        self.assertEqual(
            self.selected(matcher),
            ["Egor Zamula", "Connor McDavid"]
        )

        self.assertEqual(
            len(self.selected(query.build())),
            len(self.players)
        )

    def test_and_with_nested_one_of(self):
        query = QueryBuilder()

        matcher = (
            query
            .has_at_least(60, "points")
            .one_of(
                query.plays_in("NYR"),
                query.plays_in("EDM")
            )
            .build()
        )

        self.assertEqual(
            self.selected(matcher),
            ["Adam Fox", "Connor McDavid"]
        )

    def test_one_of_requires_alternatives(self):
        with self.assertRaises(ValueError):
            QueryBuilder().one_of()


if __name__ == "__main__":
    unittest.main()