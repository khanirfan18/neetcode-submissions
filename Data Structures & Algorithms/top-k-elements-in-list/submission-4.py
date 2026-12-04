class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        empty = {}

        for item in nums:
            if item not in empty:
                empty[item] = 1
            else:
                empty[item] += 1
            
        
            # output = sorted(empty.keys(), reverse=True)[:k]
          

        return sorted(empty, key=empty.get, reverse=True)[:k]


