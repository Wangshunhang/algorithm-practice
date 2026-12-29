"""
题号:162
题目:寻找峰值
难度:Medium
考点:二分变形
链接:https://leetcode.cn/problems/find-peak-element/

返回任一峰值下标(nums[i] > nums[i-1] 且 nums[i] > nums[i+1],两端视为 -inf)。

Constraints: 1 <= len(nums) <= 1000,相邻元素不相等。

关键:二分时比较 nums[mid] 和 nums[mid+1],峰值一定在较大的一侧。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def find_peak_element(nums: list[int]) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert find_peak_element([1,2,3,1]) in (2,)
    assert find_peak_element([1,2,1,3,5,6,4]) in (1, 5)
    assert find_peak_element([1]) == 0
    assert find_peak_element([1,2]) == 1
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
