class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        cnt = defaultdict(int)
        res = 0
        mx = 0
        for n in nums:
            cnt[n] += 1
            res = n if cnt[n] > mx else res
            mx = max(mx, cnt[n])
        return res