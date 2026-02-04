from TimeSpaceComplexityDecorator import complexity_analyzer
from collections import defaultdict

@complexity_analyzer
def word_pattern(pattern, s):
    Char_to_Word = {}
    Word_to_Char = {}
    words = s.split()
    if len(pattern) != len(words):
        return False
    
    for ch, word in zip(pattern, words):
        if ch in Char_to_Word and Char_to_Word[ch] != word:
            return False
        if word in Word_to_Char and Word_to_Char[word] != ch:
            return False
        Char_to_Word[ch] = word
        Word_to_Char[word] = ch

    return True

if __name__ == '__main__':
    pattern = "abba"
    s = "dog cat cat dog"
    print(word_pattern(pattern, s))