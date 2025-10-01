from src import (
    rec,
    factorial,
    sum_list,
    sum_list_i,
    flatten,
    binary_search_recursive,
)

def test_rec():
    assert rec(0) == 0
    assert rec(4) == 4

def test_factorial():
    assert factorial(0) == 1
    assert factorial(4) == 24

def test_sum_list_variants():
    nums = [1, 2, 3]
    assert sum_list(nums) == 6
    assert sum_list_i(nums) == 6

def test_flatten():
    assert flatten([1, [2, [3, 4], []], 5]) == [1, 2, 3, 4, 5]
    assert flatten([]) == []
    assert flatten([[[]]]) == []

def test_binary_search_recursive():
    nums = [1, 3, 5, 7, 9, 11]
    assert binary_search_recursive(nums, 1) == 0
    assert binary_search_recursive(nums, 11) == 5
    assert binary_search_recursive(nums, 6) == -1
