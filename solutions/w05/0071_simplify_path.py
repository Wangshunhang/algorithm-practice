"""
题号:71
题目:简化路径
难度:Medium
考点:栈
链接:https://leetcode.cn/problems/simplify-path/

Unix 风格路径简化(处理 . 和 .. 和多余斜杠)。

Constraints: 1 <= len(path) <= 3000,以 '/' 开头。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def simplify_path(path: str) -> str:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert simplify_path('/home/') == '/home'
    assert simplify_path('/../') == '/'
    assert simplify_path('/home//foo/') == '/home/foo'
    assert simplify_path('/a/./b/../../c/') == '/c'
    assert simplify_path('/...') == '/...'       # 三个点不是 ..
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
