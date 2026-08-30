# Last updated: 8/30/2026, 5:38:55 PM
1class Solution:
2    def isAnagram(self, s: str, t: str) -> bool:
3        if len(s) != len(t):
4            return False
5
6        char_counter = [0] * 26
7
8        for char in s:
9            i = ord(char) - ord('a')
10            char_counter[i] += 1
11
12        for char in t:
13            i = ord(char) - ord('a')
14            
15            if char_counter[i] <= 0:
16                return False
17            
18            char_counter[i] -= 1
19        
20        return True
21