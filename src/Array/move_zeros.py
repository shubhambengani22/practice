"""
Given an integer array nums, move all 0's to the end of it while maintaining the relative order of the non-zero elements.

Note that you must do this in-place without making a copy of the array.

 

Example 1:

Input: nums = [0,1,0,3,12]
Output: [1,3,12,0,0]
Example 2:

Input: nums = [0]
Output: [0]
"""
from src.res.Array.move_zeros import input as ip, output as op
from validator import are_two_arrays_same
from typing import List


def solve():
    """
    The solution of the program
    :return: None
    """
    input = ip.i_p
    results = []

    for arr in input:
        results.append(two_pointer(arr))
    print(results)

    if not are_two_arrays_same(results, op.o_p):
        print()
        print('Wrong answer')
        print('Expected output:', op.o_p)
        print('Your output:', results)


def replace_zeros_with_non_zeros(nums: List[int]) -> List[int]:
    """
    Keep 2 pointers, find a zero, find a non-zero element, swap them
    i -> zeros, j -> non-zeros
    move i till we find the first 0, then onwards, swap and increment i
    """
    i = j = 0
    if len(nums) == 1:
        return nums
    while i < j < len(nums):
        if nums[i] == 0 and nums[j] != 0:
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
        elif nums[i] != 0:
            i += 1

    return nums


def two_pointer(nums: List[int]) -> List[int]:
    """
    Instead of swapping, use i to overwrite non-zero elements, j to scan and find the non-zero element
    """
    n = len(nums)
    i = 0

    for j in range(n):
        if nums[j] != 0:
            nums[i] = nums[j]
            i += 1

    while i < n:
        nums[i] = 0
        i += 1

    return nums
