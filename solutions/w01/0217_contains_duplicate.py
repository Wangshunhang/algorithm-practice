"""
题号:217
题目:存在重复元素
难度:Easy
考点:哈希集合
链接:https://leetcode.cn/problems/contains-duplicate/

如果数组中存在某个元素出现至少两次,返回 True,否则 False。

Constraints: 1 <= len(nums) <= 10^5, -10^9 <= nums[i] <= 10^9。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""

# 方法1
# def contains_duplicate(nums: list[int]) -> bool:
#     if not nums :
#         return False
#     hashmap = dict()
#     for m in nums :
#         hashmap[m] = hashmap.get(m,0) + 1
#     for k,v in hashmap.items() :
#         if v >= 2 :
#             return True
#     return False

def contains_duplicate(nums: list[int]) -> bool:
    seen = set()
    for m in nums:
        if m in seen:
            return True
        seen.add(m)
    return False

# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert contains_duplicate([1, 2, 3, 1]) is True
    assert contains_duplicate([1, 2, 3, 4]) is False
    assert contains_duplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) is True
    assert contains_duplicate([1]) is False        # 单元素
    assert contains_duplicate([]) is False         # 空输入
    assert contains_duplicate([-1, -1]) is True    # 负数
    # assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
