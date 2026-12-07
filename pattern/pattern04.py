"""
Question: Pattern 4 (Right-Angled Number Pyramid)
-------------------------------------------------
Given an integer n, print the following number pattern of n rows,
where each row i (from 1 to n) prints the digit i repeated i times.

Example (n = 5):
1
22
333
4444
55555
"""


class Solution:
    def pattern4(self, n: int) -> None:
        """Prints the right-angled number triangle of height n."""
        for i in range(1, n + 1):
            for j in range(i):
                print(i, end="")
            print()


# Example usage (remove this block when submitting to an online judge)
if __name__ == "__main__":
    n = 5
    sol = Solution()
    sol.pattern4(n)
