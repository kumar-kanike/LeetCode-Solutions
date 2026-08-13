class Solution:
    def detectCapitalUse(self, strr: str) -> bool:
        if strr.isupper():
            return True
        if strr.islower():
            return True
        if strr.istitle():
            return True
        return False