def dbg_sum(nums, depth=0):
    """Debug helper that prints calls/returns with indentation."""
    print("  " * depth + f"call: {nums}")
    if not nums:
        print("  " * depth + "return: 0")
        return 0
    res = nums[0] + dbg_sum(nums[1:], depth + 1)
    print("  " * depth + f"return: {res}")
    return res
