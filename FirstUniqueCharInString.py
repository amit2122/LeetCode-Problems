from TimeSpaceComplexityDecorator import complexity_analyzer

@complexity_analyzer
def first_unique_char(s):
    for i in range(len(s)):
        if s.count(s[i]) == 1:
            return i
    return -1

@complexity_analyzer
def first_unique_char_brute_force(s):
    freq = {}
    for i in s:
        if i not in freq:
            freq[i]=1
        else:
            freq[i]+=1
    for i in s:
        if freq[i]==1:
            return s.index(i)
    return -1

@complexity_analyzer
def first_unique_char_optimised(s):
    freq = {}
    for char in s:
        freq[char] = freq.get(char, 0) + 1
    for i in s:
        if freq[i] == 1:
            return s.index(i)
    return -1

if __name__ == '__main__':
    s = "leetcode"
    print(first_unique_char_optimised(s))