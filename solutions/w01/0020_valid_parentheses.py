"""
题号:20
题目:有效的括号
难度:Easy
考点:栈 / 字符串
链接:https://leetcode.cn/problems/valid-parentheses/

给定只包含 '(' ')' '{' '}' '[' ']' 的字符串 s,判断括号是否有效闭合。

Constraints: 1 <= len(s) <= 10^4。

思路(先写思路再写代码):
    1、用栈，后进先出去匹配，先构造字典

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def is_valid(s: str) -> bool:
    if not s :
        return True
    match = {')':'(', '}':'{', ']':'['}
    stack = []
    for char in s :
        if char not in match :
            # 是左括号，压栈            
            stack.append(char)
        else:
            # 右括号 
            if not stack : #栈为空，说明现在来了一个右括号，但是前面没有左括号可以和它配对，栈里没有等待匹配的左括号
                return False
            top = stack.pop()
            if top != match[char]:
                return False
    return len(stack) == 0 



# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert is_valid('()') is True
    assert is_valid('()[]{}') is True
    assert is_valid('(]') is False
    assert is_valid('([)]') is False   # 注意顺序
    assert is_valid('{[]}') is True
    assert is_valid('(') is False      # 单元素/未闭合
    # assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
