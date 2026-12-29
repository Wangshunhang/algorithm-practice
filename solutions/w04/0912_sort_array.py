"""
题号:912
题目:排序数组
难度:Medium
考点:手写快排 / 归并(理解用)
链接:https://leetcode.cn/problems/sort-an-array/

对数组升序排序。

Constraints: 1 <= len(nums) <= 5*10^4, -5*10^4 <= nums[i] <= 5*10^4。

要求:自己手写快排或归并,**不要直接 return sorted(nums)**。这是理解用,不是练习调库。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def sort_array(nums: list[int]) -> list[int]:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert sort_array([5, 2, 3, 1]) == [1, 2, 3, 5]
    assert sort_array([5, 1, 1, 2, 0, 0]) == [0, 0, 1, 1, 2, 5]
    assert sort_array([1]) == [1]
    assert sort_array([-1, -100, 3, 99]) == [-100, -1, 3, 99]
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
