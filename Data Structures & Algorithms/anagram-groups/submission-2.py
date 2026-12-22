class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashMap = {}
        for string in strs:
            characters = [0] * 26
            for c in string:
                characters[ord(c) - ord('a')] += 1
            key = tuple(characters)
            if key in hashMap: hashMap[key].append(string)
            else: hashMap[key] = [string]

        output = []
        for key in hashMap:
            output.append(hashMap[key])
        return output