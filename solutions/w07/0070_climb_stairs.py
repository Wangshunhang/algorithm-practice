"""
题号:70
题目:爬楼梯
难度:Easy
考点:线性 DP 入门
链接:https://leetcode.cn/problems/climbing-stairs/

每次爬 1 或 2 阶,求爬到 n 阶的方法数。

Constraints: 1 <= n <= 45。

状态定义 f(n) = f(n-1) + f(n-2),边界 f(1)=1, f(2)=2。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def climb_stairs(n: int) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert climb_stairs(2) == 2
    assert climb_stairs(3) == 3
    assert climb_stairs(1) == 1
    assert climb_stairs(45) == 1836311903
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
