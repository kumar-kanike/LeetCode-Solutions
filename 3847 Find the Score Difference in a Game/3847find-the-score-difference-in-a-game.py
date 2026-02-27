class Solution:
    def scoreDifference(self, nums: List[int]) -> int:
        first=0
        second=0
        fis_sta=1
        sec_sta=0
        mul=1
        for i in range(len(nums)):
            if nums[i]%2!=0 and i==(6*mul)-1:
                mul+=1
                fis_sta,sec_sta=sec_sta,fis_sta
                fis_sta,sec_sta=sec_sta,fis_sta
                if sec_sta==1:
                    second+=nums[i]
                else:
                    first+=nums[i]
            elif nums[i]%2!=0:
                fis_sta,sec_sta=sec_sta,fis_sta
                if sec_sta==1:
                    second+=nums[i]
                else:
                    first+=nums[i]
            elif nums[i]%2==0 and i==(6*mul)-1:
                mul+=1
                fis_sta,sec_sta=sec_sta,fis_sta
                if sec_sta==1:
                    second+=nums[i]
                else:
                    first+=nums[i]
            else:
                if sec_sta==1:
                    second+=nums[i]
                else:
                    first+=nums[i]
                
        return first-second
                
                
            