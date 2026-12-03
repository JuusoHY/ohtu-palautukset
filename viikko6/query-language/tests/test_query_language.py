"""Viikon 6 tehtavien 3-6 yksikkotestit."""

import unittest

from player import Player
from matchers import (
    All, And, Not, Or, PlaysIn, HasAtLeast, HasFewerThan
)
from query_builder import QueryBuilder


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