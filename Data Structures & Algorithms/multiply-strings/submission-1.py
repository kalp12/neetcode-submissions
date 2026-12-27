class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if "0" in [num1, num2]: return "0"
        n = len(num1)
        m = len(num2)
        res = [0] * (n + m)
        num1, num2 = num1[::-1], num2[::-1]
        for i1 in range(n):
            for i2 in range(m):
                digit = int(num1[i1]) * int(num2[i2])
                res[i1 + i2] += digit
                res[i1 + i2 + 1] += (res[i1 + i2] // 10)
                res[i1 + i2] = (res[i1 + i2] % 10)
        res = res[::-1]
        beg = 0
        while beg < len(res) and res[beg] == 0: 
            beg += 1
        res = map(str, res[beg:])  
        return "".join(res)