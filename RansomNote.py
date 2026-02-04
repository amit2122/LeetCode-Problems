# Given two strings ransomNote and magazine, return true if ransomNote can be constructed by using the letters from magazine and false otherwise.
# Each letter in magazine can only be used once in ransomNote.

from TimeSpaceComplexityDecorator import complexity_analyzer
from collections import Counter

@complexity_analyzer
def can_construct_hashmap(ransomNote, magazine):
    """
    Using HashMap (Dictionary)
    Time Complexity: O(n + m)
    Space Complexity: O(1) or O(k) where k is unique characters
    """
    # Count characters in magazine
    char_count = {}
    for char in magazine:
        char_count[char] = char_count.get(char, 0) + 1
    
    # Check if ransomNote can be constructed
    for char in ransomNote:
        if char not in char_count or char_count[char] == 0:
            return False
        char_count[char] -= 1
    
    return True

@complexity_analyzer
def can_construct_counter(ransomNote, magazine):
    """
    Using Counter (Optimized HashMap)
    Time Complexity: O(n + m)
    Space Complexity: O(1) or O(k) where k is unique characters
    """
    # magazine_count = Counter(magazine)
    # ransom_count = Counter(ransomNote)
    
    # # Check if magazine has enough of each character
    # for char, count in ransom_count.items():
    #     if magazine_count[char] < count:
    #         return False
    
    # return True

    str1, str2 = Counter(ransomNote), Counter(magazine)
    if str1 & str2 == str1:
        return (True)
    return (False)

@complexity_analyzer
def can_construct_brute_force(ransomNote, magazine):
    """
    Brute Force - for each char in ransomNote, search in magazine
    Time Complexity: O(n * m)
    Space Complexity: O(m)
    """
    magazine_list = list(magazine)
    
    for char in ransomNote:
        if char in magazine_list:
            magazine_list.remove(char)
        else:
            return False
    
    return True

@complexity_analyzer
def can_construct_optimised(ransomNote, magazine):
    """
    Optimised Sorting and Two Pointers
    Time Complexity: O(n log n + m log m)
    Space Complexity: O(1) excluding input storage
    """
    dicts={}
    for ch in magazine:
        dicts[ch]= dicts.get(ch,0) + 1

    for ch in ransomNote:
        if dicts.get(ch,0)==0:
                return False      
        else:
            dicts[ch] -= 1
    return True 

if __name__ == '__main__':
    ransomNote = "aa"
    magazine = "ab"

    print(can_construct_counter(ransomNote, magazine))