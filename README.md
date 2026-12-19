# DSA-Programs

## Two Sum

The [Two Sum solution](two_sum.py) finds two indices in a list whose values add up to a target value.

### Program

```python
class Solution:
    def twoSum(self, nums, target):
        seen = {}

        for i, num in enumerate(nums):
            complement = target - num

            if complement in seen:
                return [seen[complement], i]

            seen[num] = i

        return []
```

### Example

The program uses:

```python
nums = [2, 7, 11, 15]
target = 9
```

Run it with:

```bash
python two_sum.py
```

Output:

```text
nums: [2, 7, 11, 15]
target: 9
indices: [0, 1]
```

### How It Works

1. Create an empty dictionary named `seen`.
2. Loop through `nums` while keeping the current index and number.
3. Calculate the complement: `target - num`.
4. Check whether the complement was already stored in `seen`.
5. If it was, return the previous complement index and the current index.
6. Otherwise, store the current number with its index.
7. If no pair is found, return an empty list.

The dictionary provides an average lookup time of `O(1)`, so the complete algorithm uses `O(n)` time and `O(n)` extra space.

## Longest Substring Without Repeating Characters

The [Longest Substring Without Repeating Characters solution](longest_substring_without_repeating_characters.py) finds the length of the longest substring that has no repeated characters.

### Program

```python
class Solution:
    def lengthOfLongestSubstring(self, s):
        last_seen = {}
        left = 0
        longest = 0

        for right, char in enumerate(s):
            if char in last_seen and last_seen[char] >= left:
                left = last_seen[char] + 1

            last_seen[char] = right
            longest = max(longest, right - left + 1)

        return longest
```

### Example

The program uses:

```python
s = "abcabcbb"
```

Run it with:

```bash
python longest_substring_without_repeating_characters.py
```

Output:

```text
s: abcabcbb
longest substring length: 3
```

The longest substrings are `"abc"`, `"bca"`, and `"cab"`; all have length `3`.

### How It Works

1. Start with `left = 0` and `longest = 0`.
2. Use `right` to move through every character in the string.
3. Store each character's latest index in `last_seen`.
4. If a character appeared at or after `left`, move `left` past its previous position.
5. Update `last_seen[char]` with the current index.
6. Calculate the current substring length as `right - left + 1`.
7. Update `longest` when the current substring is longer.
8. Return `longest` after the loop.

The sliding window checks each character once, so the time complexity is `O(n)`. The dictionary uses `O(k)` extra space, where `k` is the number of characters stored.

## Longest Palindromic Substring

The [Longest Palindromic Substring solution](longest_palindromic_substring.py) finds the longest substring of a string that reads the same forward and backward.

### Program

```python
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
```

### Example

The program uses:

```python
s = "babad"
```

Run it with:

```bash
python longest_palindromic_substring.py
```

Output:

```text
s: babad
longest palindromic substring: bab
```

Both `"bab"` and `"aba"` are valid answers for this input. The example returns `"bab"`.

### How It Works

1. Start with `best_start = 0` and `best_end = 0`, initially representing the first character.
2. For each character in `s`, treat that character as the center of a possible palindrome.
3. Call `expand` once for an odd-length palindrome, such as `"aba"`.
4. Call `expand` again for an even-length palindrome, such as `"abba"`.
5. The `expand` function moves outward while the characters on both sides match.
6. When expansion stops, the function converts the expanded boundaries back to the palindrome's valid start and end positions.
7. Compare the newly found palindrome length with the best palindrome length found so far.
8. Update `best_start` and `best_end` when the new palindrome is longer.
9. Return the substring between `best_start` and `best_end`, inclusive.

The algorithm expands around every center in the string. It uses `O(n^2)` time for the worst case and `O(1)` extra space, excluding the result string.