class Solution(object):
    def groupAnagrams(self, strs):
        group = {}
        for num in strs:
            count = {}
            for i in num:
                count[i] = count.get(i, 0) + 1
            key = str(sorted(count.items()))    
            if key in group:
                group[key].append(num)
            else:
                group[key] = [num]   
        return list(group.values())        

        