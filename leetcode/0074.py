class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])

        l, r = 0, m-1
        row = -1
        # Finding row
        while l <= r:
            row = r + l // 2
            if matrix[row][0] == target:
                return True
            elif matrix[row][0] > target:
                r = row-1
            else:
                if matrix[row][n-1] == target:
                    return True
                elif matrix[row][n-1] > target:
                    break
                else:
                    l = row+1
        
        l, r = 0, n-1
        # Finding column
        while l <= r:
            mid = r + l // 2

            if matrix[row][mid] == target:
                return True
            elif matrix[row][mid] > target:
                r = mid-1
            else:
                l = mid+1
        
        return False

                
import pytest
solution = Solution()

@pytest.mark.parametrize("matrix, target, expected", [
    ([[1,3,5,7],[10,11,16,20],[23,30,34,60]], 3, True),
    ([[1,3,5,7],[10,11,16,20],[23,30,34,60]], 13, False),
])

def test_solution(matrix, target, expected):
    assert solution.searchMatrix(matrix, target) == expected