"""
Given an m x n integer matrix matrix, if an element is 0, set its entire row and column to 0's.

You must do it in place.

Example 1:
Input: matrix = [[1,1,1],[1,0,1],[1,1,1]]
Output: [[1,0,1],[0,0,0],[1,0,1]]

Example 2:


Input: matrix = [[0,1,2,0],[3,4,5,2],[1,3,1,5]]
Output: [[0,0,0,0],[0,4,5,0],[0,3,1,0]]
"""
from src.res.Array.set_matrix_zeros import input as ip, output as op
from validator import are_two_arrays_same
from typing import List


def solve():
    """
    The solution of the program
    :return: None
    """
    input = ip.i_p
    results = []

    for matrix in input:
        results.append(without_using_auziliary_space(matrix))
    print(results)

    if not are_two_arrays_same(results, op.o_p):
        print()
        print('Wrong answer')
        print('Expected output:', op.o_p)
        print('Your output:', results)


def brute_force(matrix: List[List[int]]) -> List[List[int]]:
    zeros = []
    m = len(matrix)
    n = len(matrix[0])

    for i in range(m):
        for j in range(n):
            if matrix[i][j] == 0:
                zeros.append((i, j))

    for pair in zeros:
        
        for i in range(n):
            matrix[pair[0]][i] = 0
        for j in range(m):
            matrix[j][pair[1]] = 0
    
    return matrix


def optimised(matrix: List[List[int]]) -> List[List[int]]:
    """
    Instead of storing (i, j) -> exact positions for zeros, store the rows and columns where 0 is there in a set
    This will save the space
    """
    zero_col = set()
    zero_row = set()
    m = len(matrix)
    n = len(matrix[0])

    for i in range(m):
        for j in range(n):
            if matrix[i][j] == 0:
                zero_row.add(i)
                zero_col.add(j)

    for i in range(m):
        for j in range(n):
            if i in zero_row or j in zero_col:
                matrix[i][j] = 0

    return matrix


def without_using_auziliary_space(matrix: List[List[int]]) -> List[List[int]]:
    """
    Mark which row or column should contain zeros
    Use first column to mark which rows needs to be 0s
    Use first row to mark which columns needs to be 0s
    """
    m = len(matrix)
    n = len(matrix[0])

    # Remember whether the first row originally had a zero
    first_row_zero = any(matrix[0][j] == 0 for j in range(n))

    # Remember whether the first column originally had a zero
    first_col_zero = any(matrix[i][0] == 0 for i in range(m))

    # Use first row and column to mark rows and columns
    for i in range(1, m):
        for j in range(1, n):
            if matrix[i][j] == 0:
                matrix[i][0] = 0
                matrix[0][j] = 0

    # Zero rows based on markers in the first column
    for i in range(1, m):
        if matrix[i][0] == 0:
            for j in range(1, n):
                matrix[i][j] = 0

    # Zero columns based on markers in the first row
    for j in range(1, n):
        if matrix[0][j] == 0:
            for i in range(1, m):
                matrix[i][j] = 0

    # Handle the first row and column last
    if first_row_zero:
        for j in range(n):
            matrix[0][j] = 0

    if first_col_zero:
        for i in range(m):
            matrix[i][0] = 0

    return matrix
