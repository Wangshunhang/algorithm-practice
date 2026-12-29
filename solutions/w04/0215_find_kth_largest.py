"""
题号:215
题目:数组中的第 K 个最大元素
难度:Medium
考点:堆 / 快速选择
链接:https://leetcode.cn/problems/kth-largest-element-in-an-array/

返回数组中第 k 大的元素(排序后从大到数第 k 个)。

Constraints: 1 <= len(nums) <= 10^5, 1 <= k <= len(nums)。

Python 技巧:用 heapq.nlargest 或手写小顶堆。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def find_kth_largest(nums: list[int], k: int) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert find_kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
    assert find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
    assert find_kth_largest([1], 1) == 1
    assert find_kth_largest([-1, -2], 1) == -1   # 负数
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
