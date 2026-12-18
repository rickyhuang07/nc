class Solution:
    def intToRoman(self, num: int) -> str:
        nums = [1000, 500, 100, 50, 10, 5, 1]
        nums_to_roman = {1000: "M", 900: "CM", 500: "D", 400: "CD", 100: "C", 90: "XC", 50: "L", 40: "XL", 10: "X", 9: "IX", 5: "V", 4: "IV", 1: "I"}

        res = ""
        cur = num
        for n in nums:
            while cur > n:
                res += nums_to_roman[n]
                cur -= n
        return res

