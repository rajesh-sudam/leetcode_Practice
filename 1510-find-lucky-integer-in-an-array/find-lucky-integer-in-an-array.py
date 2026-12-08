class Solution:
    def findLucky(self, arr: list[int]) -> int:
        my_map={}
        for i in arr:
            my_map[i]=my_map.get(i,0)+1
        res=-1
        for keys,values in my_map.items():
            if keys==values:
                res=max(res,keys)
        return res

        