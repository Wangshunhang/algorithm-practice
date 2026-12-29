"""
题号:209
题目:长度最小的子数组
难度:Medium
考点:滑动窗口
链接:https://leetcode.cn/problems/minimum-size-subarray-sum/

返回和 >= target 的最短连续子数组长度,没有则返回 0。

Constraints: 1 <= len(nums) <= 10^5, nums[i] > 0。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def min_sub_array_len(target: int, nums: list[int]) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert min_sub_array_len(7, [2, 3, 1, 2, 4, 3]) == 2
    assert min_sub_array_len(4, [1, 4, 4]) == 1
    assert min_sub_array_len(11, [1, 1, 1, 1, 1, 1, 1, 1]) == 0
    assert min_sub_array_len(15, [1, 2, 3, 4, 5]) == 5  # 全用上
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
