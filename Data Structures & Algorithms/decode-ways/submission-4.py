class Solution:
    def numDecodings(self, s: str) -> int:

        memo = {}

        def dfs(i):

            # Successfully reached the end
            if i == len(s):
                return 1

            # 0 cannot be decoded alone
            if s[i] == "0":
                return 0

            # Already solved
            if i in memo:
                return memo[i]

            # Choice 1: take one digit
            res = dfs(i + 1)

            # Choice 2: take two digits if valid
            if i + 1 < len(s) and 10 <= int(s[i:i + 2]) <= 26:
                res += dfs(i + 2)

            memo[i] = res
            return res

        return dfs(0)