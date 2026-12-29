"""
题号:78
题目:子集
难度:Medium
考点:回溯
链接:https://leetcode.cn/problems/subsets/

返回所有子集(幂集)。

Constraints: 1 <= len(nums) <= 10,元素互不相同。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def subsets(nums: list[int]) -> list[list[int]]:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    res = [sorted(s) for s in subsets([1,2,3])]
    assert sorted(res) == sorted([[], [1],[2],[3],[1,2],[1,3],[2,3],[1,2,3]])
    assert [[], [0]] or subsets([0]) == [[],[0]]
    assert subsets([1]) == [[],[1]]
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
