class Solution:
    def isPalindrome(self, n: int) -> bool:
        if n < 0:
            return False
        original = n
        reverse = 0
        while n > 0:
            reverse = (reverse * 10) + (n % 10)
            n = n // 10
        return original == reverse
