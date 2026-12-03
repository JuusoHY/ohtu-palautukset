"""Parse the NHL query language into matchers."""

import re

from query_builder import QueryBuilder


_TEAM_CONDITION = re.compile(r"team\s*=\s*([A-Za-z0-9]+)")
_STAT_CONDITION = re.compile(
    r"(goals|assists|points)\s*(>=|<)\s*(\d+)"
)


def _add_condition(builder, condition):
    team_match = _TEAM_CONDITION.fullmatch(condition)

    if team_match:
        return builder.plays_in(team_match.group(1))

    stat_match = _STAT_CONDITION.fullmatch(condition)

    if stat_match:
        attribute, operator, value = stat_match.groups()

        if operator == ">=":
            return builder.has_at_least(int(value), attribute)

        return builder.has_fewer_than(int(value), attribute)

    raise ValueError(f"Virheellinen kyselyehto: {condition!r}")


def parse(query):
    """Parse team and statistics conditions joined with ``and`` and ``or``."""
    if not isinstance(query, str) or not query.strip():
        raise ValueError("Kysely ei saa olla tyhjä")

    branches = re.split(r"\s+or\s+", query.strip())
    queries = []

    for branch in branches:
        builder = QueryBuilder()

        for condition in re.split(r"\s+and\s+", branch):
            builder = _add_condition(builder, condition)

        queries.append(builder)

    if len(queries) == 1:
        return queries[0].build()

    return QueryBuilder().one_of(*queries).build()
