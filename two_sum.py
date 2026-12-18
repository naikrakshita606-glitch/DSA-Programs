class Solution:
    def twoSum(self, nums, target):
        seen = {}

        for i, num in enumerate(nums):
            complement = target - num

            if complement in seen:
                return [seen[complement], i]

            seen[num] = i

        return []


if __name__ == "__main__":
    nums = [2, 7, 11, 15]
    target = 9

    result = Solution().twoSum(nums, target)
    print(f"nums: {nums}")
    print(f"target: {target}")
    print(f"indices: {result}")
