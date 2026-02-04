from TimeSpaceComplexityDecorator import complexity_analyzer

@complexity_analyzer
def valid_anagrams(s, t):
    return True if sorted(s) == sorted(t) else False

@complexity_analyzer
def valid_anagrams_optimised(s, t):
    if len(s) != len(t):
        return False
    
    char_count = {}
    for char in s:
        char_count[char] = char_count.get(char, 0) + 1

    for char in t:
        if char not in char_count or char_count[char] == 0:
            return False
        char_count[char] -= 1
    
    if char_count[char] < 0:
        return False
    return True

if __name__ == '__main__':
    s = "anagram"
    t = "nagaram"
    print(valid_anagrams_optimised(s, t))