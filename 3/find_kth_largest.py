import heapq


def find_kth_largest(nums, k):
    min_heap = []

    for num in nums:
        heapq.heappush(min_heap, num)
        if len(min_heap) > k:
            heapq.heappop(min_heap)

    return min_heap[0]


if __name__ == "__main__":
    assert find_kth_largest([3, 2, 1, 5, 6, 4], k=2) == 5
    assert find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], k=4) == 4
    assert find_kth_largest([9, 25, 36, 1, 98, 4, 76, 32, 11, 27, 89, 44, 23, 98, 66], k=7) == 36
