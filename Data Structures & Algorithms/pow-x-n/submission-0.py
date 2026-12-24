class Solution:
    def myPow(self, x: float, n: int) -> float:
        def helper(num, ex):
            if num == 0: return 0
            if ex == 0: return 1
            res = helper(num, ex // 2)
            res *= res
            return num * res if ex % 2 else res
        res = helper(x, abs(n))
        return res if n >= 0 else 1 / res