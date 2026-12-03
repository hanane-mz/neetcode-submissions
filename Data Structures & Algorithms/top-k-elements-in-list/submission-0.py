class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #step 1
        from collections import Counter
        count=Counter(nums)
        # step 2
        b=[[] for i in range(len(nums)+1)]
        # step 3 
        for num , freq in count.items() :
            b[freq].append(num)
        # step 4 
        results=[]
        for j in range(len(b)-1,0,-1):
            for num in b[j]:
                results.append(num)
                if len(results)==k:
                    return results 
