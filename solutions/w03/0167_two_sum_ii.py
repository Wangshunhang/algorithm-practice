"""
题号:167
题目:两数之和 II - 输入有序数组
难度:Medium
考点:对撞双指针
链接:https://leetcode.cn/problems/two-sum-ii-input-array-is-sorted/

有序数组(非递减),返回和为 target 的两个数下标(从 1 开始)。

Constraints: 2 <= len(numbers) <= 3*10^4, 已排序, 只有一个答案。

要求:O(1) 额外空间(不要用 dict)。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def two_sum_ii(numbers: list[int], target: int) -> list[int]:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert two_sum_ii([2, 7, 11, 15], 9) == [1, 2]
    assert two_sum_ii([2, 3, 4], 6) == [1, 3]
    assert two_sum_ii([-1, 0], -1) == [1, 2]
    assert two_sum_ii([-3, 3, 4, 90], 0) == [1, 2]   # 负数
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
