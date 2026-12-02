class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        ss = {}
        tt = {}

        for i in range(len(s)):
            if s[i] in ss and ss[s[i]] != t[i]:
                return False

            if t[i] in tt and tt[t[i]] != s[i]:
                return False

            ss[s[i]] = t[i]
            tt[t[i]] = s[i]

        return True