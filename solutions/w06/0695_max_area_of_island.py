"""
题号:695
题目:岛屿的最大面积
难度:Medium
考点:网格 DFS
链接:https://leetcode.cn/problems/max-area-of-island/

1 表示陆地,返回最大岛屿面积(格子数)。

Constraints: 1 <= m, n <= 50。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def max_area_of_island(grid: list[list[int]]) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert max_area_of_island([[0,0,1,0,0,0,0,1,0,0,0,0,0],[0,0,0,0,0,0,0,1,1,1,0,0,0],[0,1,1,0,1,0,0,0,0,0,0,0,0],[0,1,0,0,1,1,0,0,1,0,1,0,0]]) == 6
    assert max_area_of_island([[0,0,0,0,0],[0,0,0,0,0]]) == 0
    assert max_area_of_island([[1]]) == 1
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
