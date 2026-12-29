"""
题号:416
题目:分割等和子集
难度:Medium
考点:01 背包
链接:https://leetcode.cn/problems/partition-equal-subset-sum/

判断数组能否分成两个和相等的子集。

Constraints: 1 <= len(nums) <= 200, nums[i] > 0。

关键:总和为奇数直接 False;否则转化为「能否用子集凑出 sum//2」的 01 背包。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def can_partition(nums: list[int]) -> bool:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert can_partition([1,5,11,5]) is True
    assert can_partition([1,2,3,5]) is False
    assert can_partition([1]) is False
    assert can_partition([1,1]) is True
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
