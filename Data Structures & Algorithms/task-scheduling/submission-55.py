class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        symbols = {}

        for task in tasks:
            symbols[task] = symbols.get(task, 0) + 1

        print(symbols)

        maxHeap = []


        for freq in symbols.values():
            heapq.heappush(maxHeap, -freq)

        print(maxHeap)

        time = 0
        q = deque()

        while maxHeap or q:
            time += 1

            if maxHeap:
                freq = heapq.heappop(maxHeap)
                freq += 1


                if freq != 0:
                    q.append((freq, time+n))
                    
            if q and q[0][1] == time:
                freq, _ = q.popleft()
                heapq.heappush(maxHeap, freq)

        return time


            

        

         


        
        