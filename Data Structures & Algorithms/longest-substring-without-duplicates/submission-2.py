class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        i=0
        j=0
        count=0
        max_count=0
        seen=set()
        while(j<len(s)):
            while s[j] in seen:
                seen.remove(s[i])
                count -=1
                i +=1
            seen.add(s[j])
            count +=1
            max_count=max(max_count , count)
            j+=1
        return max_count

        