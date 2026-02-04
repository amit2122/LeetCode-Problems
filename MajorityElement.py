from TimeSpaceComplexityDecorator import complexity_analyzer

@complexity_analyzer
def majority_element(nums):
    count = {word: nums.count(word) for word in nums}
    for word in count:
        if count[word] > len(nums) // 2:
            return word
    return -1

@complexity_analyzer
def majority_element_optimised(nums):
    candidate = None
    count = 0
    for num in nums:
        if count == 0:
            candidate = num
        count += 1 if num == candidate else -1
    if nums.count(candidate) > len(nums) // 2:
        return candidate
    return None

if __name__ == '__main__':
    nums = [3,2,3]
    print(majority_element_optimised(nums))