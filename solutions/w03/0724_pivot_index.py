"""
题号:724
题目:寻找数组的中心下标
难度:Easy
考点:前缀和
链接:https://leetcode.cn/problems/find-pivot-index/

返回左侧元素和等于右侧元素和的下标,没有则 -1。

Constraints: 1 <= len(nums) <= 10^4,可含负数。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def pivot_index(nums: list[int]) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert pivot_index([1, 7, 3, 6, 5, 6]) == 3
    assert pivot_index([1, 2, 3]) == -1
    assert pivot_index([2, 1, -1]) == 0
    assert pivot_index([1]) == 0            # 单元素,左右和都是0
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
