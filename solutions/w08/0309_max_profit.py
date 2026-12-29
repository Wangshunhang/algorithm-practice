"""
题号:309
题目:最佳买卖股票时机含冷冻期
难度:Medium
考点:状态机 DP
链接:https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-with-cooldown/

可多次买卖股票,卖出后次日不能买(冷冻期),求最大利润。

Constraints: 1 <= len(prices) <= 5000。

状态机:持有 / 未持有 / 冷冻期,三个状态转移。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def max_profit(prices: list[int]) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert max_profit([1,2,3,0,2]) == 3
    assert max_profit([1]) == 0
    assert max_profit([1,2]) == 1
    assert max_profit([2,1,4]) == 3
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
