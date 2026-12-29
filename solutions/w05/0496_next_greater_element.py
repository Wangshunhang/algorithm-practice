"""
题号:496
题目:下一个更大元素 I
难度:Easy
考点:单调栈
链接:https://leetcode.cn/problems/next-greater-element-i/

nums1 是 nums2 子集,对每个 nums1[i] 返回 nums2 中它右边第一个更大值,没有则 -1。

Constraints: 1 <= len(nums1) <= len(nums2) <= 1000,元素不重复。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def next_greater_element(nums1: list[int], nums2: list[int]) -> list[int]:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert next_greater_element([4,1,2], [1,3,4,2]) == [-1,3,-1]
    assert next_greater_element([2,4], [1,2,3,4]) == [3,-1]
    assert next_greater_element([1], [1]) == [-1]
    assert next_greater_element([3,1], [5,3,1]) == [-1,-1]
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
