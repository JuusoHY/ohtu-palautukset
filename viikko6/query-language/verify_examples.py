"""Tarkistaa viikon 6 tehtavien esimerkit oikealla NHL-aineistolla."""

import socket
import sys
from pathlib import Path
from urllib.error import URLError

sys.path.insert(0, str(Path(__file__).parent / "src"))

from player_reader import PlayerReader
from statistics import Statistics
from matchers import All, And, Not, Or, HasAtLeast, HasFewerThan, PlaysIn
from query_builder import QueryBuilder
from query_parser import parse


URL = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"


def check(label, actual, expected):
    if isinstance(actual, list) and isinstance(expected, list):
        actual = sorted(actual)
        expected = sorted(expected)

    if actual != expected:
        raise AssertionError(
            f"{label}\nOdotettu: {expected}\nSaatu: {actual}"
        )

    print(f"OK: {label}")


def names(stats, matcher):
    return [
        player.name
        for player in stats.matches(matcher)
    ]


def main():
    socket.setdefaulttimeout(15)

    try:
        stats = Statistics(PlayerReader(URL))
    except (URLError, OSError, TimeoutError) as error:
        print(f"VERKKOVIRHE: {error}", file=sys.stderr)
        return 2

    try:
        all_players = stats.matches(All())
        check("All", len(all_players), 899)

        expected_nyr_few = [
            "Gabe Perreault",
            "Zac Jones",
            "Connor Mackey",
            "Brennan Othmann",
            "Chad Ruhwedel",
            "Matthew Robertson",
        ]

        check(
            "Tehtava 3: Not",
            names(
                stats,
                And(
                    Not(HasAtLeast(2, "goals")),
                    PlaysIn("NYR")
                )
            ),
            expected_nyr_few
        )

        check(
            "Tehtava 3: HasFewerThan",
            names(
                stats,
                And(
                    HasFewerThan(2, "goals"),
                    PlaysIn("NYR")
                )
            ),
            expected_nyr_few
        )

        check(
            "Tehtava 4: Or",
            names(
                stats,
                Or(
                    HasAtLeast(45, "goals"),
                    HasAtLeast(70, "assists")
                )
            ),
            [
                "Mitch Marner",
                "Connor McDavid",
                "William Nylander",
                "Nathan MacKinnon",
                "Leon Draisaitl",
                "Nikita Kucherov",
            ]
        )

        check(
            "Tehtava 4: sisakkainen Or",
            names(
                stats,
                And(
                    HasAtLeast(70, "points"),
                    Or(
                        PlaysIn("COL"),
                        PlaysIn("FLA"),
                        PlaysIn("BOS")
                    )
                )
            ),
            [
                "David Pastrnak",
                "Sam Reinhart",
                "Nathan MacKinnon",
                "Cale Makar",
                "Aleksander Barkov",
            ]
        )

        query = QueryBuilder()

        check(
            "Tehtava 5: QueryBuilder",
            names(
                stats,
                query
                .plays_in("NYR")
                .has_at_least(10, "goals")
                .has_fewer_than(20, "goals")
                .build()
            ),
            [
                "Alexis Lafrenière",
                "Jonny Brodzinski",
                "Adam Fox",
            ]
        )

        check(
            "Tehtava 6: one_of",
            names(
                stats,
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
            ),
            [
                "Egor Zamula",
                "Connor McDavid",
                "Evan Bouchard",
                "Rasmus Ristolainen",
                "Nick Seeler",
                "Leon Draisaitl",
                "Cam York",
                "Jamie Drysdale",
                "Travis Sanheim",
            ]
        )

        check(
            "Tehtava 7: parse ja AND",
            names(
                stats,
                parse(
                    "team = NYR and goals >= 10 and goals < 20"
                )
            ),
            [
                "Alexis Lafrenière",
                "Jonny Brodzinski",
                "Adam Fox",
            ]
        )

        check(
            "Tehtava 7: parse ja OR",
            names(
                stats,
                parse(
                    "team = PHI and assists >= 10 and goals < 10 "
                    "or team = EDM and points >= 50"
                )
            ),
            [
                "Egor Zamula",
                "Connor McDavid",
                "Evan Bouchard",
                "Rasmus Ristolainen",
                "Nick Seeler",
                "Leon Draisaitl",
                "Cam York",
                "Jamie Drysdale",
                "Travis Sanheim",
            ]
        )

    except AssertionError as error:
        print(f"TARKISTUS EPAONNISTUI: {error}", file=sys.stderr)
        return 1

    print("\nKAIKKI KURSSIN ESIMERKIT TAYSMASIVAT!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())