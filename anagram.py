# Python program to find minimum number of characters
# to be removed to make two strings anagram.
from collections import defaultdict

def remAnagram(s1, s2):
    
    map = defaultdict(int)

    for ch in s1:
        map[ch] += 1

    for ch in s2:
        map[ch] -= 1

    ans = sum(abs(count) for count in map.values())
        
    return ans

if __name__ == "__main__":
    str1 = "bcadeh"
    str2 = "hea"
    print(remAnagram(str1, str2))
