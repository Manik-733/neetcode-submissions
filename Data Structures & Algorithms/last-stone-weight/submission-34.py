class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        print("initial: ", stones)
        stones.sort()

        if len(stones) > 1:
            s1 = stones.pop()
            s2 = stones.pop()


            if s1 != s2:
                stones.append(s1-s2)

            return self.lastStoneWeight(stones)

        return stones[0] if stones else 0


    #     class KthLargest:

    # def __init__(self, k: int, nums: List[int]):
    #     self.k = k
    #     self.minHeap = nums
    #     heapq.heapify(self.minHeap)
    #     while len(self.minHeap)>self.k:
    #         heapq.heappop(self.minHeap)



    # def add(self, val: int) -> int:

    #     heapq.heappush(self.minHeap, val)
    #     if len(self.minHeap)>self.k:
    #         heapq.heappop(self.minHeap)
    #     print(self.minHeap)

    #     return self.minHeap[0]


        
