class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        res = {}


        for i in points:
            x1 = i[0]
            y1 = i[1]
            print(f"x1: {x1}, y1: {y1}")

            dist = math.sqrt((x1 - 0)**2 + (y1 - 0)**2) 
            print(dist)           
            res[(x1, y1)] = dist

        sorted_res = sorted(res.items(), key=lambda x: x[1])


        final = []

        for i in range(k):
            final.append(list(sorted_res[i][0]))

        return final
        




        



    #     class Solution:
    # def lastStoneWeight(self, stones: List[int]) -> int:

    #     while len(stones) > 1:
    #         stones.sort()
    #         s1 = stones.pop()
    #         s2 = stones.pop()


    #         if s1 != s2:
    #             stones.append(s1-s2)

    #     return stones[0] if stones else 0