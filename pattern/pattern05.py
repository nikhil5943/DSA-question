"""
Problem: 986. Pattern 5 (takeUforward)

Question:
Given an integer n, recreate the inverted right-angled star pattern for any value of n.

For n = 5, the pattern should look like:
*****
****
***
**
*

Example 1:
Input: n = 4
Output:
****
***
**
*

Example 2:
Input: n = 2
Output:
**
*

Constraints:
1 <= n <= 100
"""


class Solution:
    def pattern5(self, n: int) -> None:
        """Print an inverted right-angled triangle of stars using nested loops."""
        for i in range(n, 0, -1):
            for j in range(i):
                print("*", end="")
            print()

    # Alternative Pythonic approach using string multiplication:
    # def pattern5(self, n: int) -> None:
    #     for i in range(n, 0, -1):
    #         print("*" * i)


if __name__ == "__main__":
    sol = Solution()
    sol.pattern5(5)


'''for i in range(5,0,-1):
    print(i*"*")'''