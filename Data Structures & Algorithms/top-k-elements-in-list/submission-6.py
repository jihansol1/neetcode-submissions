class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        h = {}

        for i, num in enumerate(nums):
            h[num] = h.get(num, 0) + 1
        
        arr = []
        for num, count in h.items():
            arr.append([count, num])
        arr.sort()

        res = []

        while len(res) < k:
            res.append(arr.pop()[1])
        return res

# time complexity: O(nlogn)
# space complexity: O(n)
