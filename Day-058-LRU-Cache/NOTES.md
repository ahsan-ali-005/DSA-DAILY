# Day 58: LRU Cache (LeetCode 146)

## Code Understanding
**Approach of code: (thinking when code)**
- Need O(1) lookup → hash map `cache` (key → Node)
- Need O(1) order tracking + removal from the middle → doubly linked list
- Two dummy nodes: `left` (oldest side) and `right` (newest side), so the list is never empty and there are no None edge cases
- Order is fixed: least recently used is always `left.next`, most recently used is always `right.prev`
- `remove(node)`: connect its prev and next to each other
- `insert(node)`: put it just before `right` (becomes most recent)
- `get`: if key exists → remove the node, insert it again (now most recent), return its value; else return -1
- `put`: if key exists → remove the old node; create a new node, store it in the map, insert it; if `len(cache) > cap` → `lru = left.next`, remove it from the list and `del` it from the map

## Dry Run Takeaway
Every touch (get or put) moves the node to the right end, so the left end is always the next victim.

Capacity = 2:
- `put(1,1)` → list: 1
- `put(2,2)` → list: 1, 2
- `get(1)` → 1 moves to the right → list: 2, 1
- `put(3,3)` → list: 2, 1, 3 → size 3 > 2 → evict `left.next` = 2 → list: 1, 3
- `get(2)` → not in map → -1

## Pattern
**Hash Map + Doubly Linked List (Design)**
- Hash map gives O(1) find, linked list gives O(1) order change
- Same "dummy node" idea as Merge Two Sorted Lists, here with two dummies (both ends)

## Complexity
- **Time:** O(1) for both `get` and `put`. Map lookup is O(1), and `remove`/`insert` only change a few pointers.
- **Space:** O(capacity). The map and list hold at most `cap` nodes (plus the 2 dummies).

## Things to remember
- A singly linked list can't remove a node in O(1) (it needs the previous node). That is why the list is doubly linked.
- The node must store the `key` too, not just the value. Eviction needs `lru.key` to delete the entry from the map.
- Evicting means two deletions: from the list AND from the map. Forgetting the map is a silent bug.
- `get` also counts as "use", so it must move the node to the newest end.
- In `put` for an existing key, remove the old node first, otherwise two nodes for one key stay in the list.

## Edge Cases
- `get` on a missing key → `-1`
- `put` on an existing key → value updated, no eviction, key becomes most recent
- `capacity = 1` → every new `put` evicts the previous key
- `put` exactly at capacity → no eviction; only when size goes over `cap`
- `get` then `put` order matters → `get(1)` saves key 1 from eviction