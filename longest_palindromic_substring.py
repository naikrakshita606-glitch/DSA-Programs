class Solution(object):
    def longestPalindrome(self, s):
        best_start = best_end = 0

        def expand(left, right):
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            return left + 1, right - 1

        for center in range(len(s)):
            for left, right in (expand(center, center), expand(center, center + 1)):
                if right - left > best_end - best_start:
                    best_start, best_end = left, right

        return s[best_start:best_end + 1]


if __name__ == "__main__":
    s = "babad"
    result = Solution().longestPalindrome(s)

    print(f"s: {s}")
    print(f"longest palindromic substring: {result}")
