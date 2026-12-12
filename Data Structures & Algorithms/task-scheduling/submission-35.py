import heapq
from collections import Counter, deque

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        count = Counter(tasks)

        maxHeap = [-freq for freq in count.values()]
        heapq.heapify(maxHeap)

        q = deque()
        time = 0

        while maxHeap or q:
            time += 1

            if maxHeap:
                freq = heapq.heappop(maxHeap)

                freq += 1

                if freq != 0:
                    q.append((freq, time + n))

            if q and q[0][1] == time:
                freq, ready_time = q.popleft()
                heapq.heappush(maxHeap, freq)

        return time