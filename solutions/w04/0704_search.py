"""
题号:704
题目:二分查找
难度:Easy
考点:二分查找模板
链接:https://leetcode.cn/problems/binary-search/

在有序数组中查找 target,返回下标,没有则 -1。

Constraints: 1 <= len(nums) <= 10^4,无重复。

要求:手写二分,每次把 mid 打印出来看范围如何收缩,理解之后再闭卷。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def search(nums: list[int], target: int) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert search([-1,0,3,5,9,12], 9) == 4
    assert search([-1,0,3,5,9,12], 2) == -1
    assert search([5], 5) == 0
    assert search([5], -5) == -1
    assert search([1,2], 2) == 1            # 右端点边界
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
