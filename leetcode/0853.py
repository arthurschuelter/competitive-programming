class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        n = len(speed)

        stack = [0] * n
        for i in range(n):
            stack[i] = (position[i], speed[i])
        
        stack = sorted(stack)
        cont = 0
        while stack:
            p, s = stack.pop()
            t = (target - p) / s
            cont += 1
            while stack:
                p2, s2 = stack.pop()
                t2 = (target - p2) / s2

                if (t2 > t):
                    stack.append((p2, s2))
                    break


        return cont

import pytest

solution = Solution()
@pytest.mark.parametrize("target, position, speed, expected", [
    (12, [10,8,0, 5, 3], [2,4,1, 1, 3], 3),
    (10, [3], [3], 1),
    (100, [0,1,2,3,4], [1,2,3,4,5], 5),
])

def test_solution(target, position, speed, expected):
    assert solution.carFleet(target, position, speed) == expected