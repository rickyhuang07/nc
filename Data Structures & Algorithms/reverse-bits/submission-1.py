class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        orig = bin(n)
        xor = (1 << 32) - 1
        return orig ^ xor