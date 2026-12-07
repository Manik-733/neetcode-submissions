class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:


        stones.sort()
        print("initial: ", stones)



        if len(stones) > 1:
            s1 = stones[len(stones)-1]
            s2 = stones[len(stones)-2]

            print("s1: ", s1, "s2: ", s2)

            if s1 == s2:
                stones.remove(s1)
                print(stones)
                stones.remove(s2)
                print(stones)
        
            else:
                stones.remove(s2)
                stones.remove(s1)
                s1 = s1 - s2
                stones.append(s1)
                print("final: ", stones)

            return self.lastStoneWeight(stones)

        return stones[0] if stones else 0

        







    # def add(self, val: int) -> int:

    #     self.nums.append(val)
    #     self.nums.sort()
    #     print(self.nums)
    #     len1 = len(self.nums)


    #     return self.nums[len1 - self.k]