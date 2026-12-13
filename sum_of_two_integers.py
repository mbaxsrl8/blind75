# Tags: bit-manipulation

class Solution:
    def getSum(self, a: int, b: int) -> int:
        MASK = 0xFFFFFFFF
        MAX_INT = 0x7FFFFFFF

        while b != 0:
            carry = ((a & b) << 1) & MASK
            a = (a ^ b) & MASK
            b = carry

        return a if a <= MAX_INT else a - (MASK + 1)
    
if __name__ == '__main__':
    sol = Solution()
    print(sol.getSum(-1, 1))
