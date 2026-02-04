from TimeSpaceComplexityDecorator import complexity_analyzer

@complexity_analyzer
def contains_duplicates(nums):
    seen = set()
    duplicates = []
    for num in nums:
        if num in seen and num not in duplicates:
            duplicates.append(num)
        seen.add(num)
    return True if duplicates else False

@complexity_analyzer
def contains_duplicates_brute_force(nums):
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] == nums[j]:
                return True
    return False

@complexity_analyzer
def contains_duplicates_optimised(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False

if __name__ == '__main__':
    nums = [1, 2, 3, 1, 4, 5, 2]
    print(contains_duplicates_optimised(nums))