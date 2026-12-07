"""
Problem: 975. Pattern 3 (takeUforward)

Given an integer n, recreate the pattern below for any value of N.
For N = 5, the pattern should look like:
1
12
123
1234
12345

Example 1:
Input: n = 4
Output:
1
12
123
1234

Example 2:
Input: n = 2
Output:
1
12

Constraints:
1 <= n <= 100
"""


class Solution:
    def pattern3(self, n):
        for i in range(1, n + 1):
            for j in range(1, i + 1):
                print(j, end="")
            print()


if __name__ == "__main__":
    sol = Solution()
    sol.pattern3(5)
