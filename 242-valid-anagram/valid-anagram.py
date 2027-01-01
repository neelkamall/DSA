class Solution(object):
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False
        count = {}    
        for num in s:
            count[num] = count.get(num, 0) + 1
        for ch in t:
            if count.get(ch, 0) == 0:
                return False
            count[ch] = count[ch] - 1
        return True        


           
        
        