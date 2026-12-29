"""
题号:56
题目:合并区间
难度:Medium
考点:排序 + 扫描
链接:https://leetcode.cn/problems/merge-intervals/

合并所有重叠区间。

Constraints: 1 <= len(intervals) <= 10^4, start <= end。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def merge(intervals: list[list[int]]) -> list[list[int]]:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert merge([[1,3],[2,6],[8,10],[15,18]]) == [[1,6],[8,10],[15,18]]
    assert merge([[1,4],[4,5]]) == [[1,5]]           # 端点相接也算重叠
    assert merge([[1,4],[0,4]]) == [[0,4]]
    assert merge([[1,4],[2,3]]) == [[1,4]]           # 完全包含
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
