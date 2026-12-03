class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrammap=defaultdict(list)
        for word in strs :
            count=[0]*26 #from 'a' to 'z'
            for i in word :
                index=ord(i)-ord('a')
                count[index] += 1
            anagrammap[tuple(count)].append(word)
        return list(anagrammap.values())
        
