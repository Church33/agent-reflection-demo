def first_index(nums, target):
    """在升序（允许重复）数组中返回首次出现的下标，找不到返回 -1。要求 O(log n)。"""
    left, right = 0, len(nums) - 1
    result = -1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            result = mid
            right = mid - 1
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return result
