class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        mid=len(nums)/2
        hashmap={}
        i=0
        while(i<len(nums)):
            if nums[i] not in hashmap:
                hashmap[nums[i]]=1
            else:
                hashmap[nums[i]] +=1
            i+=1
        
        for key ,val in hashmap.items():
            if val > mid:
                return key
        