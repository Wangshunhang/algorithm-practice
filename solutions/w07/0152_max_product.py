"""
题号:152
题目:乘积最大子数组
难度:Medium
考点:双状态 DP
链接:https://leetcode.cn/problems/maximum-product-subarray/

返回乘积最大的连续子数组的乘积。

Constraints: 1 <= len(nums) <= 2*10^4, nums[i] != 0。

关键:同时维护 max_prod 和 min_prod(负数会让最小值变最大)。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def max_product(nums: list[int]) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert max_product([2,3,-2,4]) == 6
    assert max_product([-2,0,-1]) == 0
    assert max_product([-2,3,-4]) == 24
    assert max_product([-2]) == -2
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
