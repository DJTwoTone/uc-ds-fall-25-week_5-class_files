def binary_search_recursive(nums, target):
    """Return the index of target in sorted nums, or -1 if not found."""
    def go(lo, hi):
        if lo > hi:
            return -1
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            return go(mid + 1, hi)
        return go(lo, mid - 1)
    return go(0, len(nums) - 1)
