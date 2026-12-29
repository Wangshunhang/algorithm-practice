"""
题号:33
题目:搜索旋转排序数组
难度:Medium
考点:二分变形
链接:https://leetcode.cn/problems/search-in-rotated-sorted-array/

升序数组在某处旋转过,查找 target 下标,没有则 -1。

Constraints: 1 <= len(nums) <= 5000,无重复元素。

关键:先判断 mid 落在哪一段有序区间。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def search_rotated(nums: list[int], target: int) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert search_rotated([4,5,6,7,0,1,2], 0) == 4
    assert search_rotated([4,5,6,7,0,1,2], 3) == -1
    assert search_rotated([1], 0) == -1
    assert search_rotated([1], 1) == 0
    assert search_rotated([1,3], 3) == 1
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
