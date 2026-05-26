class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:

        # Process string s
        s = list(s)
        k = 0

        for i in range(len(s)):
            if s[i] != '#':
                s[k] = s[i]
                k += 1
            elif k > 0:
                k -= 1

        # Process string t
        t = list(t)
        p = 0

        for i in range(len(t)):
            if t[i] != '#':
                t[p] = t[i]
                p += 1
            elif p > 0:
                p -= 1

        # Compare effective lengths
        if k != p:
            return False

        # Compare characters
        for i in range(k):
            if s[i] != t[i]:
                return False

        return True