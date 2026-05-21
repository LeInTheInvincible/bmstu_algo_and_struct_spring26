def count_less_equal(matrix, target):
    n = len(matrix)
    count = 0
    row, col = n - 1, 0

    while row >= 0 and col < n:
        if matrix[row][col] <= target:
            count += row + 1
            col += 1
        else:
            row -= 1

    return count


def kth_smallest(matrix, k):
    n = len(matrix)
    left, right = matrix[0][0], matrix[n - 1][n - 1]

    while left < right:
        mid = (left + right) // 2
        count = count_less_equal(matrix, mid)
        if count < k:
            left = mid + 1
        else:
            right = mid

    return left


matrix_ = [
    [1, 5, 9],
    [10, 11, 13],
    [12, 13, 15]
]
assert kth_smallest(matrix_, 1) == 1
assert kth_smallest(matrix_, 8) == 13


