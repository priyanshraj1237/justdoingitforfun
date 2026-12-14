class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        i=0 #pointing val 
        j=0 #pointing non-val
        count=0
        while(j<len(nums)):
            if nums[j]!= val:
                nums[i],nums[j]=nums[j],nums[i]
                i+=1
            j +=1
        return i

        