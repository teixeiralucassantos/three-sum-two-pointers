"""Zero-sum triples, built from scratch via sort and two pointers:
finds every unique triple of elements from `nums` that sums to
zero - in O(n^2) time (after an O(n log n) sort), rather than the
O(n^3) every-triple check a naive solution would need."""

from __future__ import annotations

__all__ = ["three_sum"]


def three_sum(nums: list[int]) -> list[list[int]]:
    """Returns every unique triple (as a sorted 3-element list)
    from `nums` whose elements sum to zero. No triple is repeated,
    even if `nums` contains duplicate values.

    After sorting `nums`, each index `i` is tried in turn as the
    triple's smallest element, and the remaining two elements are
    found with a two-pointer scan (`left` just after `i`, `right`
    at the end) across the sorted remainder - exactly the same
    "move the pointer on the side that needs adjusting" technique
    as the classic two-sum-on-a-sorted-array problem, applied once
    per choice of the first element.

    Two separate duplicate-skipping steps keep every result unique
    despite repeated values in the input: skipping a repeated `i`
    avoids re-trying the same first element, and skipping repeated
    values at `left` (and symmetrically at `right`) after a match
    is found avoids re-finding the identical triple shifted only
    by which copy of a repeated value was used.
    """
    nums = sorted(nums)
    n = len(nums)
    results: list[list[int]] = []

    for i in range(n - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        if nums[i] > 0:
            break

        left, right = i + 1, n - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                results.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1
                while left < right and nums[right] == nums[right + 1]:
                    right -= 1

    return results
