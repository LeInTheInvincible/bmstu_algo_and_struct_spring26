def length_of_lis(nums):
    if not nums:
        return 0

    def binary_search(arr, target):
        left, right = 0, len(arr)
        while left < right:
            mid = (left + right) // 2
            if arr[mid] < target:
                left = mid + 1
            else:
                right = mid
        return left

    tails = []

    for num in nums:
        pos = binary_search(tails, num)

        if pos == len(tails):
            tails.append(num)
        else:
            tails[pos] = num

    return len(tails)


if __name__ == "__main__":
    assert length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert length_of_lis([1, 3, 6, 7, 9, 4, 10, 5, 6]) == 6
    assert length_of_lis([9, 9, 9, 9, 2]) == 1
