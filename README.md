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