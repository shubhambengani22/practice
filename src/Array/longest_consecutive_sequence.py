"""
Given an unsorted array of integers nums, return the length of the longest consecutive elements sequence.

You must write an algorithm that runs in O(n) time.

 

Example 1:

Input: nums = [100,4,200,1,3,2]
Output: 4
Explanation: The longest consecutive elements sequence is [1, 2, 3, 4]. Therefore its length is 4.
Example 2:

Input: nums = [0,3,7,2,5,8,4,6,0,1]
Output: 9
Example 3:

Input: nums = [1,0,1,2]
Output: 3
"""
from src.res.Array.longest_consecutive_sequence import input as ip, output as op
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
        results.append(count_only_beginning_of_sequence(arr))
    print(results)

    if not are_two_arrays_same(results, op.o_p):
        print()
        print('Wrong answer')
        print('Expected output:', op.o_p)
        print('Your output:', results)


def brute_force(nums: List[int]) -> int:
    """
    For every number, check if the next number exists and update the count
    """
    max_count = 0

    for num in nums:
        count = 1
        i = 1
        while True:
            if num + i in nums:
                count += 1
                i += 1
            else:
                break
        max_count = max(max_count, count)

    return max_count


def brute_force_with_set(nums: List[int]) -> int:
    max_count = 0

    num_set = set(nums)
    
    for num in nums:
        count = 1
        i = 1
        while True:
            if num + i in num_set:
                count += 1
                i += 1
            else:
                break
        max_count = max(max_count, count)

    return max_count


def count_only_beginning_of_sequence(nums: List[int]) -> int:
    num_set = set(nums)
    max_count = 0

    for num in num_set:
        count = 1
        i = 1
        if num - 1 not in num_set:
            while True:
                if num + i in num_set:
                    count += 1
                    i += 1
                else:
                    break
            max_count = max(max_count, count)

    return max_count