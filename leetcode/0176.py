class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        res = [0] * n
        sure = [0] * n

        stack = []
        for idx, temp in enumerate(temperatures):
            if sure[idx] == 1:
                continue

            # Build the stack
            j = idx
            while j < n and temperatures[j] <= temp:
                stack.append((j, temperatures[j]))
                j += 1
            
            if j == n:
                j = n-1
            

            # Pop the stack
            cont = 0
            while len(stack) > 0:
                i, t = stack.pop()
                cont += 1
                if t < temperatures[j]:
                    res[i] = cont
                if temperatures[i] >= temperatures[idx]:
                    sure[i] = 1

        return res

import pytest

solution = Solution()

@pytest.mark.parametrize("temperatures, expected", [
    ([73,74,75,71,69,72,76,73], [1,1,4,2,1,1,0,0]),
    ([30,40,50,60], [1,1,1,0]),
    ([30,60,90], [1,1,0]),
    ([30,60,90,60,30,90], [1,1,0,2,1,0]),
])

def test_solution(temperatures, expected):
    assert solution.dailyTemperatures(temperatures) == expected