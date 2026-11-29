class Solution:
    def search(self, nums: list[int], target: int) -> int:
        n = len(nums)
        l, r = 0, n-1
        pos = -1

        while l <= r:
            mid = (r + l) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                r = mid-1
            else:
                l = mid+1

        return pos
        
import pytest

solution = Solution()

@pytest.mark.parametrize("nums, target, expected", [
    ([-1,0,3,5,9,12], 9, 4),
    ([-1,0,3,5,9,12], 2, -1),
    ([5], 5, 0),
])

def test_solution(nums, target, expected):
    assert solution.search(nums, target) == expected