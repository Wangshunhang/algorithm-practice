"""
题号:322
题目:零钱兑换
难度:Medium
考点:完全背包
链接:https://leetcode.cn/problems/coin-change/

用最少硬币数凑出 amount,不能凑出返回 -1。

Constraints: 1 <= len(coins) <= 12, 0 <= amount <= 10^4。

完全背包模板:dp[0]=0, dp[i]=min(dp[i], dp[i-c]+1)。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def coin_change(coins: list[int], amount: int) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert coin_change([1,2,5], 11) == 3
    assert coin_change([2], 3) == -1
    assert coin_change([1], 0) == 0
    assert coin_change([2,5], 5) == 1
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
