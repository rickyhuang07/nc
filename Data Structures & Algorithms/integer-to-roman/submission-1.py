class Solution:
    def intToRoman(self, num: int) -> str:
        nums = [1000, 500, 100, 50, 10, 5, 1]
        nums_to_roman = {1000: "M", 500: "D", 100: "C", 50: "L", 10: "X", 5: "V", 1: "I"}

        res = ""
        cur = num
        while cur > 0:
            for i in range (len(nums)):
                if nums[i] < cur:
                    if cur >= 4 * nums[i]:
                        res += nums_to_roman[nums[i]] + nums_to_roman[nums[i - 1]]
                        cur -= 4 * nums[i]
                        break
                    elif cur >= 9 * nums[i]:
                        res += nums_to_roman[nums[i]] + nums_to_roman[nums[i - 2]]
                        cur -= 9 * nums[i]
                        break
                    else:
                        res += nums_to_roman[nums[i]]
                        cur -= nums[i]
                        break
        return res

