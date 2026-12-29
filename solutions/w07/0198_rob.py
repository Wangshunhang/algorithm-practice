"""
题号:198
题目:打家劫舍
难度:Medium
考点:线性 DP
链接:https://leetcode.cn/problems/house-robber/

不能偷相邻两家,求最大金额。

Constraints: 1 <= len(nums) <= 100, 0 <= nums[i] <= 400。

状态:dp[i] = max(dp[i-1], dp[i-2] + nums[i])。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def rob(nums: list[int]) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert rob([1,2,3,1]) == 4
    assert rob([2,7,9,3,1]) == 12
    assert rob([5]) == 5
    assert rob([0]) == 0
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
