"""
题号:150
题目:逆波兰表达式求值
难度:Medium
考点:栈(OD 模拟高频)
链接:https://leetcode.cn/problems/evaluate-reverse-polish-notation/

计算逆波兰表达式(+ - * /,整除向零截断)。

Constraints: 1 <= len(tokens) <= 10^4,保证表达式合法。

注意:Python 的 // 是向下取整,不是向零,负数除法要小心。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def eval_rpn(tokens: list[str]) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert eval_rpn(['2','1','+','3','*']) == 9
    assert eval_rpn(['4','13','5','/','+']) == 6
    assert eval_rpn(['10','6','9','3','+','-11','*','/','*','17','+','5','+']) == 22
    assert eval_rpn(['-1','2','/']) == 0    # 向零截断,不是 floor
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
