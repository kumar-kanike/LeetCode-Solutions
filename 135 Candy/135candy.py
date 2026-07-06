class Solution:
    def candy(self, ratings: List[int]) -> int:
        n=len(ratings)
        ltr=[1]*n
        rtl=[1]*n
        m=n-1
        ans=0
        for i in range(1,n):
            print(i)
            if ratings[i]>ratings[i-1]:
                ltr[i]=ltr[i-1]+1
            if ratings[m-i]>ratings[(m-i)+1]:
                rtl[m-i]=rtl[(m-i)+1]+1
        for  i in range(n):
            ans += max(ltr[i],rtl[i])
        return ans
        