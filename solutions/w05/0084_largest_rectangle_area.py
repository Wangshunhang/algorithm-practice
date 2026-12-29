"""
题号:84
题目:柱状图中最大的矩形
难度:Hard
考点:单调栈(尽力理解)
链接:https://leetcode.cn/problems/largest-rectangle-in-histogram/

返回柱状图中能拼出的最大矩形面积。

Constraints: 1 <= len(heights) <= 10^5。

技巧:单调递增栈,首尾各加一个 0 作哨兵,弹出时计算面积。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def largest_rectangle_area(heights: list[int]) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert largest_rectangle_area([2,1,5,6,2,3]) == 10
    assert largest_rectangle_area([2,4]) == 4
    assert largest_rectangle_area([1]) == 1
    assert largest_rectangle_area([5,5,5]) == 15
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
