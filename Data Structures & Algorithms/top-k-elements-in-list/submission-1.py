class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        empty_arr = {}

        for i in range(len(nums)):
            if nums[i] not in empty_arr:
                empty_arr[nums[i]] = 1
            else:
                empty_arr[nums[i]] += 1

        
        sorted_arr = sorted(empty_arr,key=empty_arr.get, reverse=True)

        return sorted_arr[:k]
            

                
