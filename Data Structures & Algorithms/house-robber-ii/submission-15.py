class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0]

        

        def helper(start, end):
            rob1, rob2 = 0, 0
            for n in range(start, end+1):
                temp = max(rob1 + nums[n], rob2)

                rob1 = rob2
                rob2 = temp

            return rob2

        n=len(nums)
        return max(helper(0,n-2), helper(1, n-1))
            
        