class Solution:
    def vowelConsonantScore(self, s: str) -> int:
        vowels=['a','e','i','o','u']
        cons = 0
        vowel=0
        for c in s:
            if c.isalpha():
                if c in vowels:
                    vowel +=1
                else:
                    cons +=1
        if cons==0 :
            return 0
        else:
            return floor(vowel/cons)
            
        
            