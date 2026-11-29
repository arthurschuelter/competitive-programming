class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        if n == 1: return ["()"]

        res = []
        n -= 1

        def dfs(o, c, s):
            if o == 0 and c == 0:
                res.append(s + ")")
                return

            if o > 0:
                dfs(o-1, c, s + "(")
            
            if c >= o:
                dfs(o, c-1, s + ")")


        dfs(n, n, "(")
        return res

import pytest
solution = Solution()
@pytest.mark.parametrize("n, expected", [
    (1, ["()"]),
    (2, ["(())", "()()"]),
    (3, ["((()))", "(()())", "(())()", "()(())", "()()()"]),
])
def test_solution(n, expected):
    assert solution.generateParenthesis(n) == expected