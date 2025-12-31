def two_sum(nums, target):
    seen = {}  # stores number -> index

    for index, num in enumerate(nums):
        complement = target - num

        if complement in seen:
            return [seen[complement], index]

        seen[num] = index

    return []  # safety return
