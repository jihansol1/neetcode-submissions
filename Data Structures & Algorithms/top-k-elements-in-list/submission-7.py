class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count = {}
        bucket = [[] for i in range(len(nums) + 1)]

        for num in nums:
            count[num] = count.get(num, 0) + 1

        for num, count in count.items():
            bucket[count].append(num)

        res = []

        for i in range(len(bucket) - 1, -1, -1):
            for num in bucket[i]:
                res.append(num)
                if len(res) == k:
                    return res


# time complexity: O(n)
# space complexity: O(n)
