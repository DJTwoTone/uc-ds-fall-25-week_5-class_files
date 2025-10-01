def sum_list(nums):
    """Sum a list recursively using slicing (simplest to read)."""
    if not nums:
        return 0
    return nums[0] + sum_list(nums[1:])
