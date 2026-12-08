class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        nums.sort()

        # for i in range(len(nums)):
        #     if nums[i] not in res:
        #         res.append(nums[i])
        return nums[len(nums)-k]

        maxHeap = []


        heapq.heapify(maxHeap)

        print(maxHeap)



# class Solution:
#     def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

#         minHeap = []

#         for x, y in points:
#             dist = (x**2) + (y**2)
#             minHeap.append([dist, x, y])

#         heapq.heapify(minHeap)

#         res = []
#         while k > 0:
#             dist, x, y = heapq.heappop(minHeap)
#             res.append([x, y])
#             k-=1

#         return res