"""
题号:350
题目:两个数组的交集 II
难度:Easy
考点:计数 / Counter
链接:https://leetcode.cn/problems/intersection-of-two-arrays-ii/

返回两个数组的交集(每个元素出现次数取较小值)。结果顺序不限。

Constraints: 1 <= len(nums) <= 1000。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def intersect(nums1: list[int], nums2: list[int]) -> list[int]:
    if not nums1 or not nums2 :
        return []  
    if len(nums1) > len(nums2) :
        nums1,nums2 = nums2,nums1 #交换用短的数组作为判断基准(构造hash表)
    hashmap = dict()
    res = list()
    for x in  nums1 :
        hashmap[x] = hashmap.get(x,0) + 1 #将数组转为计次哈希表，这里也可以用Counter类生成
    for y in nums2 :
        if hashmap.get(y,0) > 0 :
            res.append(y)
            hashmap[y] -= 1
    return res

# 用counter类 不用考虑key不存在时error，Counter对象遍历到不存在的key默认返回0
from collections import Counter
def intersect(nums1: list[int], nums2: list[int]) -> list[int]:
    if not nums1 or not nums2 :
        return []  
    if len(nums1) > len(nums2) :
        nums1,nums2 = nums2,nums1 #交换用短的数组作为判断基准(构造hash表) 
    hashmap = Counter(nums1)
    res = list()
    for y in nums2 :
        if hashmap[y] > 0 :
            res.append(y)
            hashmap[y] -= 1
    return res
        


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert sorted(intersect([1, 2, 2, 1], [2, 2])) == [2, 2]
    assert sorted(intersect([4, 9, 5], [9, 4, 9, 8, 4])) == [4, 9]
    assert intersect([1], [2]) == []               # 无交集
    assert sorted(intersect([1, 1], [1])) == [1]    # 重复元素取较小次数
    # assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
