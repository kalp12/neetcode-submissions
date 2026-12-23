class Solution:
    def isHappy(self, n: int) -> bool:
        def cal(x):
            curr = 0
            while x > 0:
                digit = x % 10
                curr += digit * digit
                x //= 10
            return curr
        seen = set()
        while n != 1:
            n = cal(n)
            if n in seen: return False
            seen.add(n)
        return True