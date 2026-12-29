"""
题号:46
题目:全排列
难度:Medium
考点:回溯模板
链接:https://leetcode.cn/problems/permutations/

返回所有排列(不重复)。

Constraints: 1 <= len(nums) <= 6,元素互不相同。

回溯三要素:路径、选择列表、结束条件。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def permute(nums: list[int]) -> list[list[int]]:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    import itertools
    assert sorted(permute([1,2,3])) == sorted(map(list, itertools.permutations([1,2,3])))
    assert sorted(permute([0,1])) == [[0,1],[1,0]]
    assert permute([1]) == [[1]]
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
