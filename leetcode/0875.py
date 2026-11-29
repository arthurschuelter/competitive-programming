from math import ceil

class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        n = len(piles)
        if n == 1:
            return ceil(piles[0] / h)

        ub = -1
        lb = 0

        for p in piles:
            lb += p
            ub = max(ub, p)
        
        lb = ceil(lb/h)

        min_speed = ceil(ub/h)
        max_speed = ub

        res = ub
        while min_speed <= max_speed:
            speed = (max_speed + min_speed) // 2

            time = 0
            for p in piles:
                time += ceil(p / speed)
            
            # Koko can slow down, maybe...
            if time <= h:
                res = min(speed, res)
                max_speed = speed-1
            
            # Koko needs to speed up
            elif time > h:
                min_speed = speed+1
        
        return res
        
import pytest

solution = Solution()
@pytest.mark.parametrize("piles, h, expected", [
    ([30,11,23,4,20], 5, 30),
    ([3,6,7,11], 8, 4),
    ([332484035,524908576,855865114,632922376,222257295,690155293,112677673,679580077,337406589,290818316,877337160,901728858,679284947,688210097,692137887,718203285,629455728,941802184], 823855818, 14),
])

def test_solution(piles, h, expected):
    assert solution.minEatingSpeed(piles, h) == expected 