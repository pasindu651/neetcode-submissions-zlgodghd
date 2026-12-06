class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # create a list (where index is the count) of size n since elements occur between 0 - n times
        # first run through the list builds frequency dictionary
        frequency = {}
        for n in nums:
            frequency[n] = frequency.get(n, 0) + 1

        buckets = [[] for i in range(len(nums) + 1)]
        for n in set(nums):
            count = frequency[n]
            buckets[count].append(n)
        # walk the buckets list backwards
        result = []
        for bucket in reversed(buckets):
            for n in bucket: 
                result.append(n)
            if(len(result) == k):
                return result




