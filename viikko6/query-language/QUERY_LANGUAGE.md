# NHL query language

The query language turns a text expression into a matcher for NHL players. The
public API is `parse(query)`, which returns an object with a `test(player)`
method. The parser uses the existing `QueryBuilder` and matcher classes.

## Syntax

```text
query       := and_expression ("or" and_expression)*
and_expression := condition ("and" condition)*
condition   := "team" "=" TEAM
             | STAT ">=" INTEGER
             | STAT "<" INTEGER
STAT        := "goals" | "assists" | "points"
```

Team names and integer thresholds are compared as given. Thresholds are
non-negative integers. Whitespace is allowed around comparison operators;
`and` and `or` must be separated from their operands by whitespace. Keywords
and field names are lowercase. Parentheses are not part of the supported
syntax. Empty queries and malformed or unsupported conditions raise
`ValueError`.

`and` binds more strongly than `or`. In other words, the parser groups each
`and` expression first, then combines those groups as alternatives.

## Examples

Import `parse` from the parser module (with the project's `src` directory on
the Python import path):

```python
from query_parser import parse
```

Select the three New York Rangers in the given goals range:

```python
matcher = parse("team = NYR and goals >= 10 and goals < 20")
```

The result includes Alexis Lafrenière, Jonny Brodzinski, and Adam Fox.

Combine two alternatives:

```python
matcher = parse(
    "team = PHI and assists >= 10 and goals < 10 "
    "or team = EDM and points >= 50"
)
```

This returns the same nine players as the `one_of` example from assignment 6:
Egor Zamula, Connor McDavid, Evan Bouchard, Rasmus Ristolainen, Nick Seeler,
Leon Draisaitl, Cam York, Jamie Drysdale, and Travis Sanheim.

`parse()` returns a matcher; use it with the existing statistics API:

```python
players = statistics.matches(matcher)
```

## Implementation

The parser recognizes each atomic condition and translates it into the
corresponding `QueryBuilder` method:

- `team = XXX` calls `plays_in("XXX")`.
- `field >= number` calls `has_at_least(number, field)`.
- `field < number` calls `has_fewer_than(number, field)`.

Conditions in an `and` group are appended to one builder, whose `build()` result
is an `And` matcher. The parser separates `or` alternatives into branches and
combines their builders with `QueryBuilder.one_of()`. Comparisons are therefore
still performed by the existing matcher implementations, not by the parser.

```mermaid
flowchart TD
    A[Query string] --> B[Split into OR branches]
    B --> C[Split each branch into AND conditions]
    C --> D{Condition}
    D -->|team = XXX| E[QueryBuilder.plays_in]
    D -->|field >= number| F[QueryBuilder.has_at_least]
    D -->|field < number| G[QueryBuilder.has_fewer_than]
    E --> H[Build branch matcher]
    F --> H
    G --> H
    H --> I{More than one branch?}
    I -->|Yes| J[QueryBuilder.one_of]
    I -->|No| K[Return branch matcher]
    J --> L[Return combined matcher]
```

The grouping below illustrates why `and` has higher precedence: each branch is
fully combined before alternatives are joined with `or`.

```mermaid
flowchart LR
    Q[Query] --> O[OR alternatives]
    O --> A1[AND group 1]
    O --> A2[AND group 2]
    A1 --> B1[Build branch 1]
    A2 --> B2[Build branch 2]
    B1 --> R[Combine with one_of]
    B2 --> R
```
