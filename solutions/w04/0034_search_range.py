"""
题号:34
题目:查找元素的第一个和最后一个位置
难度:Medium
考点:二分找左右边界
链接:https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/

有序数组(可重复),返回 target 首次和末次下标;没有则 [-1,-1]。

Constraints: 0 <= len(nums) <= 10^5。

要求:O(log n),即分别用二分找左边界和右边界。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def search_range(nums: list[int], target: int) -> list[int]:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert search_range([5,7,7,8,8,10], 8) == [3, 4]
    assert search_range([5,7,7,8,8,10], 6) == [-1, -1]
    assert search_range([], 0) == [-1, -1]          # 空数组
    assert search_range([1], 1) == [0, 0]
    assert search_range([1,1,1], 1) == [0, 2]        # 全相同
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
