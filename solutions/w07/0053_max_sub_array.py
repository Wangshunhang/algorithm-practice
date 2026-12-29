"""
题号:53
题目:最大子数组和
难度:Medium
考点:Kadane 算法
链接:https://leetcode.cn/problems/maximum-subarray/

返回和最大的连续子数组的和。

Constraints: 1 <= len(nums) <= 10^5,可全为负数。

Kadane:cur = max(n, cur + n); best = max(best, cur)。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def max_sub_array(nums: list[int]) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert max_sub_array([-2,1,-3,4,-1,2,1,-5,4]) == 6
    assert max_sub_array([1]) == 1
    assert max_sub_array([5,4,-1,7,8]) == 23
    assert max_sub_array([-3,-1,-2]) == -1   # 全负数,答案是最小负数
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
