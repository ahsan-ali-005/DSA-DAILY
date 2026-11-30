# Day 59: Merge k Sorted Lists (LeetCode 23)

## Code Understanding
**Approach of code:**
- k lists are given, each already sorted. Merging one by one is slow, so merge them in pairs.
- Loop while more than 1 list remains:
  - Take lists in pairs (`i`, `i + 1`).
  - If the count is odd, the last list pairs with `None`.
  - Merge each pair with `mergeList` and store the result in `mergedLists`.
  - `lists = mergedLists`, so the count is roughly halved each round.
- When 1 list is left, return `lists[0]`.
- `mergeList` is the same dummy/tail merge as Merge Two Sorted Lists: attach the smaller node, move on, attach the leftover list at the end.

## Dry Run Takeaway
Every round halves the number of lists, so the work is "merge two lists" repeated log k times.

`[[1,4,5],[1,3,4],[2,6]]`
- Round 1: merge(L0, L1) = `1,1,3,4,4,5`, merge(L2, None) = `2,6`. Now 2 lists.
- Round 2: merge those two = `1,1,2,3,4,4,5,6`. Now 1 list.
- Loop ends, return `lists[0]`.

## Pattern
**Divide and Conquer (pairwise merge)**
- Same merge logic as Merge Two Sorted Lists.
- The other valid pattern is Heap / Priority Queue (k-way merge): keep the front node of each list in a min-heap.

## Complexity
- **Time:** O(N log k). There are log k rounds, and each round touches all N nodes once.
- **Space:** O(k) for the `mergedLists` array. Nodes are relinked, not copied.

## Things to remember.
- With a single list, the `while` is skipped, so the return after the loop is needed there too.
- Odd count of lists: the last one pairs with `None`.
- Complex problems can be built from a problem I already solved (here, Merge Two Sorted Lists).

## Edge Cases
- `[]` → `[]`
- `[[]]` → `[]`
- `[[1]]` → `[1]`
- `[[], [1]]` → `[1]`
- odd k, e.g. `[[1],[2],[3]]` → `[1,2,3]`