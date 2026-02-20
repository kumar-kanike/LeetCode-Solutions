class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        result=[]
        for b in bulbs:
            if b not in result:
                result.append(b)
            else:
                result.remove(b)
        return sorted(result)
            
        