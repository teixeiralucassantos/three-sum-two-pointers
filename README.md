# three-sum-two-pointers

Zero-sum triples, built entirely from scratch via sort and two
pointers: finds every unique triple summing to zero in O(n^2),
instead of the O(n^3) a naive every-triple check would need.

## Decisions worth knowing

- **Sorting first turns the problem into a two-pointer scan per
  choice of the smallest element** - for each index `i` tried as
  the triple's first element, the remaining two are found exactly
  the same way as the classic two-sum-on-a-sorted-array problem:
  move the left pointer right when the running sum is too small,
  move the right pointer left when it's too big.
- **Two separate duplicate-skipping steps keep results unique
  despite repeated input values**: skipping a repeated `i` avoids
  re-trying the same first element, and skipping repeated values
  at `left`/`right` right after a match avoids re-finding the
  identical triple shifted only by which copy of a repeated value
  was used - both are necessary; either alone still lets duplicate
  triples through.
- **An early break when `nums[i] > 0`** (after sorting) stops the
  outer loop as soon as the smallest remaining candidate is
  already positive - three non-negative numbers, at least one
  positive, can never sum to zero, so every later `i` can be
  skipped at once rather than individually.

## Usage

```python
from three_sum_two_pointers import three_sum

three_sum([-1, 0, 1, 2, -1, -4])
# [[-1, -1, 2], [-1, 0, 1]]
```

## Tests

`pytest` (7 tests) plus an end-to-end demo: a financial-
transaction zero-net-triple scenario, the classic textbook
example, heavy duplication (an all-zeros array), degenerate cases,
and 100 random arrays matched against an exhaustive
`itertools.combinations`-based scan.

- `test_many_random_arrays_match_an_exhaustive_combinations_scan`
  is the strongest available correctness check - confirming the
  two duplicate-skipping steps never drop a genuinely distinct
  triple nor let a duplicate through, verified against literally
  checking every 3-element combination.
- `test_heavy_duplication_does_not_produce_repeated_triples`
  specifically targets the scenario the duplicate-skipping logic
  exists to handle.

## Known limitations

- This finds zero-sum triples specifically; a general "triples
  summing to an arbitrary target" variant would need a small
  change (subtracting the target before the two-pointer scan) that
  this implementation does not expose as a parameter.
- Each returned triple is sorted ascending; the function does not
  preserve or report the original indices the values came from.
