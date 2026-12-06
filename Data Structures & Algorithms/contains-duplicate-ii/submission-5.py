class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        i=0
        j=i+1
        while(j<len(nums)):
            if abs(i-j)>k:
                i+=1
            if nums[i]==nums[j]:
                return True
            j+=1
        return False
        