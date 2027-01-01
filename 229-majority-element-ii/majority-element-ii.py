class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        n = len(nums)
        cand1 = cand2 = None
        cnt1 = cnt2 = 0

        for num in nums:
            if num == cand1: 
                cnt1+=1
            elif num == cand2:
                cnt2 +=1
            elif cnt1 ==0:
                cand1 , cnt1 = num , 1
            elif cnt2 == 0:
                cand2 , cnt2 = num , 1
            else:
                cnt1 -=1
                cnt2 -= 1
            
        cnt1 = cnt2 = 0
        for num in nums:
            if num == cand1 :
                cnt1 +=1 
            elif num == cand2:
                cnt2 +=1
        
        result = []

        if cnt1 > n//3 :
            result.append(cand1)
        if cnt2 > n//3 :
            result.append(cand2)

        return result
        