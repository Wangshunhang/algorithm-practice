"""
题号:303
题目:区域和检索 - 数组不可变
难度:Easy
考点:前缀和
链接:https://leetcode.cn/problems/range-sum-query-immutable/

实现 NumArray 类,支持 sum_range(left, right) 返回闭区间和。

Constraints: 1 <= len(nums) <= 10^4,最多 10^4 次调用。

关键:构造函数里预处理前缀和,每次查询 O(1)。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


class NumArray:
    def __init__(self, nums: list[int]):
        ...  # TODO: 实现

    def sum_range(self, left: int, right: int) -> int:
        ...  # TODO: 实现


# ---------- 边界用例 ----------
if __name__ == "__main__":
    na = NumArray([-2, 0, 3, -5, 2, -1])
    assert na.sum_range(0, 2) == 1
    assert na.sum_range(2, 5) == -1
    assert na.sum_range(0, 0) == -2         # 单点
    assert na.sum_range(0, 5) == -3         # 全体
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
