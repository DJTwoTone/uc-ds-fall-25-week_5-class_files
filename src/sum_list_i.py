def sum_list_i(nums):
    """Sum a list recursively using indices (avoids slice copying)."""
    def go(i):
        if i == len(nums):
            return 0
        return nums[i] + go(i + 1)
    return go(0)
