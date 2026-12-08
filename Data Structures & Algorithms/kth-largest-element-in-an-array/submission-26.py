class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        nums.sort()

        # for i in range(len(nums)):
        #     if nums[i] not in res:
        #         res.append(nums[i])
        return nums[len(nums)-k]



