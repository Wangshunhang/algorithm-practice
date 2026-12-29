"""
题号:503
题目:下一个更大元素 II
难度:Medium
考点:循环数组 + 单调栈
链接:https://leetcode.cn/problems/next-greater-element-ii/

环形数组中,对每个元素返回下一个更大值,没有则 -1。

Constraints: 1 <= len(nums) <= 10^4,可含重复。

技巧:遍历 2n 长度,下标取 i % n。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def next_greater_elements(nums: list[int]) -> list[int]:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert next_greater_elements([1,2,1]) == [2,-1,2]
    assert next_greater_elements([1,2,3,4,3]) == [2,3,4,-1,4]
    assert next_greater_elements([5]) == [-1]
    assert next_greater_elements([3,3,3]) == [-1,-1,-1]
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
