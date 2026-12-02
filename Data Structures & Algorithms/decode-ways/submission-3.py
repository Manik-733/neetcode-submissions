class Solution:
    def numDecodings(self, s: str) -> int:
        memo = {len(s): 1}

        def count(i):
            if i in memo:
                return memo[i]
            if s[i] == "0":
                return 0

            ways = count(i + 1)
            if i + 1 < len(s) and 10 <= int(s[i:i + 2]) <= 26:
                ways += count(i + 2)

            memo[i] = ways
            return ways

        return count(0)