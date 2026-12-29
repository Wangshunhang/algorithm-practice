"""
题号:22
题目:括号生成
难度:Medium
考点:回溯 + 剪枝
链接:https://leetcode.cn/problems/generate-parentheses/

生成 n 对括号的所有合法组合。

Constraints: 1 <= n <= 8。

剪枝:左括号剩余可加,右括号只有在已用右 < 已用左时才可加。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def generate_parenthesis(n: int) -> list[str]:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert sorted(generate_parenthesis(3)) == sorted(['((()))','(()())','(())()','()(())','()()()'])
    assert generate_parenthesis(1) == ['()']
    assert sorted(generate_parenthesis(2)) == sorted(['(())','()()'])
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
