class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        res = []
        final_res = []

        for point in points:

            x = point[0]
            y = point[1]

            dist = x**2 + y**2

            res.append((dist, point))
            

        res.sort()

        for i in range(k):
            final_res.append(res[i][1])
         

        return final_res
        