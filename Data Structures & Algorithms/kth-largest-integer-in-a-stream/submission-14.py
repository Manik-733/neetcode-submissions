class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.nums = nums
        

    def add(self, val: int) -> int:

        self.nums.append(val)
        newList = self.nums.sort()
        print(self.nums)
        print(self.nums[self.k-1])

        len1 = len(self.nums)


        return self.nums[len1 - self.k]

        [null,3,3,3,5,6]

        
