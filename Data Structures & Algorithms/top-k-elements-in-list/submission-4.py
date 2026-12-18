class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        t1, t2 = 0 , 0
        k1, k2 = 0, 0
        for i in range (len(nums)):
            count[nums[i]] = 1 + count.get(nums[i], 0)
        for key in count:
            if count[key] > t1:
                t2 = t1
                k2 = k1
                t1 = count[key]
                k1 = key

            elif count[key] > t2:
                t2 = count[key]
                k2 = key
        return [k2, k1]    
        