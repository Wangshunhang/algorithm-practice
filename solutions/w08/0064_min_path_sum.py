"""
题号:64
题目:最小路径和
难度:Medium
考点:网格 DP
链接:https://leetcode.cn/problems/minimum-path-sum/

m×n 网格,只能向右/向下,返回从左上到右下路径最小和。

Constraints: 1 <= m, n <= 200。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def min_path_sum(grid: list[list[int]]) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert min_path_sum([[1,3,1],[1,5,1],[4,2,1]]) == 7
    assert min_path_sum([[1,2,3],[4,5,6]]) == 12
    assert min_path_sum([[5]]) == 5
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
