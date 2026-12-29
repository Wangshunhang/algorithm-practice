"""
题号:239
题目:滑动窗口最大值
难度:Hard
考点:单调队列
链接:https://leetcode.cn/problems/sliding-window-maximum/

返回每个大小为 k 的滑动窗口的最大值。

Constraints: 1 <= len(nums) <= 10^5, 1 <= k <= len(nums)。

单调队列:队首永远是当前窗口最大值,队尾入队时把比新元素小的全弹出。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def max_sliding_window(nums: list[int], k: int) -> list[int]:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert max_sliding_window([1,3,-1,-3,5,3,6,7], 3) == [3,3,5,5,6,7]
    assert max_sliding_window([1], 1) == [1]
    assert max_sliding_window([1,-1], 1) == [1,-1]
    assert max_sliding_window([7,2,4], 2) == [7,4]
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
