from TimeSpaceComplexityDecorator import complexity_analyzer

@complexity_analyzer
def two_sum(array, target):
    seen = {}
    pairs = []

    for i, num in enumerate(array):
        complement = target - num
        if complement in seen:
            pairs.append((seen[complement], i))
        seen[num] = i
    return pairs

@complexity_analyzer
def two_sum_brute_force(array, target):
    pairs = []
    n = len(array)
    for i in range(n):
        for j in range(i + 1, n):
            if array[i] + array[j] == target:
                pairs.append((i, j))
    return pairs

if __name__ == '__main__':
    array = [1,2,3,4,5,6]
    target = 9
    print(two_sum_brute_force(array, target))