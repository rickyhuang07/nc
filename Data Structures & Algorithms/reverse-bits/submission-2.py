class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        orig = int(bin(n)[2:])
        xor = (1 << 32) - 1
        return orig ^ xor