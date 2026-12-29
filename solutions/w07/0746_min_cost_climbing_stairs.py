"""
题号:746
题目:使用最小花费爬楼梯
难度:Easy
考点:DP
链接:https://leetcode.cn/problems/min-cost-climbing-stairs/

cost[i] 是爬过第 i 阶的花费,可从第 0 或 1 阶开始,求到楼顶最小花费。

Constraints: 2 <= len(cost) <= 1000。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def min_cost_climbing_stairs(cost: list[int]) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert min_cost_climbing_stairs([10,15,20]) == 15
    assert min_cost_climbing_stairs([1,100,1,1,1,100,1,1,100,1]) == 6
    assert min_cost_climbing_stairs([1,2]) == 1
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
