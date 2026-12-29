"""
题号:560
题目:和为 K 的子数组
难度:Medium
考点:前缀和 + 哈希
链接:https://leetcode.cn/problems/subarray-sum-equals-k/

返回和为 k 的连续子数组个数。

Constraints: 1 <= len(nums) <= 2*10^4, -1000 <= nums[i] <= 1000, k 任意。

注意:数组可能有负数,所以不能用滑动窗口;用「前缀和 + 哈希表计数」。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def subarray_sum(nums: list[int], k: int) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert subarray_sum([1, 1, 1], 2) == 2
    assert subarray_sum([1, 2, 3], 3) == 2
    assert subarray_sum([1], 0) == 0
    assert subarray_sum([-1, -1, 1], 0) == 1
    assert subarray_sum([1], 1) == 1
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
