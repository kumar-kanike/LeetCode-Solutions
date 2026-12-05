
class Solution:
    def countAndSay(self, n: int) -> str:
        seqs = ["1"]
        for _ in range(29):
            res = ""
            currCh = ""
            currLen = 0
            for ch in seqs[-1]:
                if not currLen or ch == currCh:
                    currCh = ch
                    currLen += 1
                else:
                    res += str(currLen) + currCh
                    currLen = 1
                    currCh = ch
            res += str(currLen) + currCh

            seqs.append(res)

        return seqs[n - 1]