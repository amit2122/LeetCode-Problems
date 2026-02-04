from TimeSpaceComplexityDecorator import complexity_analyzer

@complexity_analyzer
def jewels_in_stones(jewels, stones):
    """
    Using HashSet (set) for O(1) lookup
    Time Complexity: O(n + m) where n = jewels length, m = stones length
    Space Complexity: O(n) for the set
    """
    jewels_set = set(jewels)
    count = 0
    for stone in stones:
        if stone in jewels_set:
            count += 1
    return count

@complexity_analyzer
def jewels_in_stones_brute_force(jewels, stones):
    """
    Brute force without hashmap
    Time Complexity: O(n * m)
    Space Complexity: O(1)
    """
    count = 0
    for stone in stones:
        if stone in jewels:
            count += 1
    return count

@complexity_analyzer
def jewels_in_stones_count(jewels, stones):
    """
    Using Counter
    Time Complexity: O(n + m)
    Space Complexity: O(m)
    """
    from collections import Counter
    jewels_set = set(jewels)
    stones_count = Counter(stones)
    return sum(stones_count[char] for char in jewels_set if char in stones_count)

if __name__ == '__main__':
    jewels = "aA"
    stones = "aAAbbbb"
    
    print(jewels_in_stones_brute_force(jewels, stones))