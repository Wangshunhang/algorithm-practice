"""
题号:213
题目:打家劫舍 II
难度:Medium
考点:环形 DP
链接:https://leetcode.cn/problems/house-robber-ii/

环形排列的房子,首尾相邻,求最大金额。

Constraints: 1 <= len(nums) <= 100。

技巧:拆成两次直线问题 —— 抢 0..n-2 或抢 1..n-1,取 max。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def rob_ii(nums: list[int]) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert rob_ii([2,3,2]) == 3
    assert rob_ii([1,2,3,1]) == 4
    assert rob_ii([1]) == 1
    assert rob_ii([1,2]) == 2
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
