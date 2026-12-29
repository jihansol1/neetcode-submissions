class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # use a hash map to store alphabet:count for s & t
        # compare the hash map to see if they are the same

        if len(s) != len(t):
            return False

        s_map = {}
        t_map = {}

        for i in range(len(s)):
            s_map[s[i]] = s_map.get(s[i], 0) + 1
            t_map[t[i]] = t_map.get(t[i], 0) + 1

        if s_map == t_map:
            return True
        return False


# time complexity: O(n + m)
# space complexity: O(1)