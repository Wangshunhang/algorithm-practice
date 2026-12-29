"""
题号:221
题目:最大正方形
难度:Medium
考点:网格 DP
链接:https://leetcode.cn/problems/maximal-square/

返回只含 '1' 的最大正方形面积。

Constraints: 1 <= m, n <= 300。

转移:dp[i][j] = min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) + 1。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def maximal_square(matrix: list[list[str]]) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert maximal_square([['1','0','1','0','0'],['1','0','1','1','1'],['1','1','1','1','1'],['1','0','0','1','0']]) == 4
    assert maximal_square([['0','1'],['1','0']]) == 1
    assert maximal_square([['0']]) == 0
    assert maximal_square([['1']]) == 1
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
