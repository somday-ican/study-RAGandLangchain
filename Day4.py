stack = []
stack.append(1)
stack.append(2)

top = stack[-1]
x = stack.pop()

print(top, x)

from collections import deque

q = deque()
q.append(1)
q.append(2)
front = q.popleft()
print(front)

d = {}
d['a'] = [1]
print(d.get('b', 0))
d.setdefault("a", [])
print(d)
s = {1, 2, 3}
print(2 in s)

import heapq
heap = [3, 1, 2]
heapq.heapify(heap)
heapq.heappush(heap, 0)
print(heapq.heappop(heap))
print(heapq.heappop(heap))
print(heapq.nlargest(2, [1, 5, 3, 2]))

import bisect
arr = [1, 3, 5, 7]
print(bisect.bisect_left(arr, 5))
print(bisect.bisect_right(arr, 5))
