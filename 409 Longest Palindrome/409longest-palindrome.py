class Solution:
    def longestPalindrome(self, s: str) -> int:
        odd=0
        even_len=0
        max_len=0
        str_map={}
        found=False
        for i in range(len(s)):
            """
            str_map[s[i]] = 1+ str_map.get(s[i],0)
            if str_map[s[i]]%2!=0:
                odd = 1
                odd_count.add(s[i])
            else:
                odd_count.remove(s[i])
                print(odd_count)
                odd =  0 if len(odd_count)==0 else 1
                even_len = str_map[s[i]]
            max_len = max(max_len,odd+even_len)
        return max_len
        """
            str_map[s[i]] = 1+str_map.get(s[i],0)
        lent=0
        od=0
        for key,val in str_map.items():
            print(key,val)
            lent = lent +  ((val // 2)*2)
            if val%2 != 0:
                od = 1
            print(lent,od)
            max_len=max(max_len,lent+od)
        return max_len


            
        
