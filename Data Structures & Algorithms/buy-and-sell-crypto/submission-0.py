class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #i --mini  stock
        mini=prices[0]
        # j-iterate over all stock
        maxi_profit=0
        j=0
        while(j<len(prices)):
            mini=min(mini,prices[j])
            if prices[j]>mini :
                profit=prices[j]-mini
                maxi_profit=max(maxi_profit ,profit)
            j+=1
                
        return maxi_profit


        