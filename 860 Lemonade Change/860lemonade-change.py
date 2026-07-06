class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        wallet = [0, 0]  
        for b in bills:
            if b == 5:
                wallet[0] += 1
            elif b == 10:
                wallet[1] += 1
                wallet[0] -= 1
            else:  # b == 20
                if wallet[1] > 0:
                    wallet[1] -= 1
                    wallet[0] -= 1
                else:
                    wallet[0] -= 3
            if wallet[0] < 0:
                return False
        return True
