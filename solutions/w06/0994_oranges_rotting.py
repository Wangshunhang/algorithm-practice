"""
题号:994
题目:腐烂的橘子
难度:Medium
考点:多源 BFS
链接:https://leetcode.cn/problems/rotting-oranges/

0 空、1 新鲜、2 腐烂;每分钟腐烂橘子会让相邻新鲜橘子腐烂。返回全部腐烂所需分钟,不可能则 -1。

Constraints: 1 <= m, n <= 10。

关键:开始时把所有腐烂橘子入队(多源 BFS)。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def oranges_rotting(grid: list[list[int]]) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert oranges_rotting([[2,1,1],[1,1,0],[0,1,1]]) == 4
    assert oranges_rotting([[2,1,1],[0,1,1],[1,0,1]]) == -1
    assert oranges_rotting([[0,2]]) == 0       # 没有新鲜橘子
    assert oranges_rotting([[1]]) == -1        # 永远不会腐烂
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
