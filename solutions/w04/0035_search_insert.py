"""
题号:35
题目:搜索插入位置
难度:Easy
考点:二分查找
链接:https://leetcode.cn/problems/search-insert-position/

有序数组无重复,返回 target 的下标;不存在则返回应插入的位置。

Constraints: 1 <= len(nums) <= 10^4, nums 已排序。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def search_insert(nums: list[int], target: int) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert search_insert([1,3,5,6], 5) == 2
    assert search_insert([1,3,5,6], 2) == 1
    assert search_insert([1,3,5,6], 7) == 4   # 插入末尾
    assert search_insert([1,3,5,6], 0) == 0   # 插入开头
    assert search_insert([1], 0) == 0
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
