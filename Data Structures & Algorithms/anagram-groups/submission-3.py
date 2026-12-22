class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashMap = defaultdict(list)
        for string in strs:
            characters = [0] * 26
            for c in string:
                characters[ord(c) - ord('a')] += 1
            key = tuple(characters)
            hashMap[key].append(string)

        return list(hashMap.values())