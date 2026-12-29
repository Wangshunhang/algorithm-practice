"""
题号:79
题目:单词搜索
难度:Medium
考点:回溯 + 网格
链接:https://leetcode.cn/problems/word-search/

在网格中搜索单词(相邻格上下左右,不可重复使用)。

Constraints: 1 <= m, n <= 6, 1 <= len(word) <= 15。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def exist(board: list[list[str]], word: str) -> bool:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert exist([['A','B','C','E'],['S','F','C','S'],['A','D','E','E']], 'ABCCED') is True
    assert exist([['A','B','C','E'],['S','F','C','S'],['A','D','E','E']], 'SEE') is True
    assert exist([['A','B','C','E'],['S','F','C','S'],['A','D','E','E']], 'ABCB') is False
    assert exist([['A']], 'A') is True
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
