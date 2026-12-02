class Solution:
    def isPalindrome(self, s: str) -> bool:
        a=""
        for each in s:
            if each.isalnum():
                a+=each.lower()
        print(a)
        return a==a[::-1]

