class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        # my_map = {}

        # for i in nums:
        #     my_map[i] = my_map.get(i, 0) + 1

        # for key, value in my_map.items():
        #     if value > 1:
        #         return key

        # return -1
        seen=set()
        for i in nums:
            if i in seen:
                return i
            else:
                seen.add(i)
        return -1