class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        f = {}
        for x in nums:
            f[x] = f.get(x, 0) + 1

        b = [[] for _ in range(len(nums) + 1)]
        for x, c in f.items():
            b[c].append(x)

        r = []
        for i in range(len(nums), 0, -1):
            r += b[i]
            if len(r) >= k:
                return r[:k]