class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count = [0]*256

        for i in s:
            count[ord(i)] += 1
        
        for j in t:
            count[ord(j)] -= 1
        
        for v in range(len(count)):
            if count[v] != 0:
                return False
        
        return True        