"""
题号:300
题目:最长递增子序列
难度:Medium
考点:序列 DP
链接:https://leetcode.cn/problems/longest-increasing-subsequence/

返回最长严格递增子序列长度。

Constraints: 1 <= len(nums) <= 2500。

O(n^2) DP 先写对;会了再试 O(n log n) 的二分 + tails 数组。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def length_of_lis(nums: list[int]) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert length_of_lis([10,9,2,5,3,7,101,18]) == 4
    assert length_of_lis([0,1,0,3,2,3]) == 4
    assert length_of_lis([7,7,7,7]) == 1    # 严格递增,相同不算
    assert length_of_lis([1]) == 1
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
