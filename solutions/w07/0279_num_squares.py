"""
题号:279
题目:完全平方数
难度:Medium
考点:完全背包
链接:https://leetcode.cn/problems/perfect-squares/

返回和为 n 的最少完全平方数个数。

Constraints: 1 <= n <= 10^4。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def num_squares(n: int) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert num_squares(12) == 3    # 4+4+4
    assert num_squares(13) == 2    # 4+9
    assert num_squares(1) == 1
    assert num_squares(4) == 1
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
