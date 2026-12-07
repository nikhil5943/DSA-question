"""
Pattern 1: N x N Star Grid
Time Complexity: O(n^2)
Space Complexity: O(1)
"""


class Solution:
    def pattern1(self, n: int) -> None:
        """Prints an n x n grid of asterisks using nested loops."""
        for i in range(n):          # Controls the number of rows
            for j in range(n):      # Controls the number of columns
                print("*", end="")  # Print '*' without moving to a new line
            print()                 # Move to the next line after each row

    def pattern1_m2(self, n: int) -> None:
        """Prints an n x n grid of asterisks using string multiplication."""
        for _ in range(n):
            print("*" * n)


if __name__ == "__main__":
    n = 5
    sol = Solution()
    sol.pattern1_m2(n)
