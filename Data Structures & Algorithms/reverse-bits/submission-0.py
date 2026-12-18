class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        xor = (1 << 32) - 1
        return n ^ xor