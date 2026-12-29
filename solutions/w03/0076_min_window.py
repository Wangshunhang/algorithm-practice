"""
题号:76
题目:最小覆盖子串
难度:Hard
考点:滑动窗口(了解思路即可)
链接:https://leetcode.cn/problems/minimum-window-substring/

返回 s 中涵盖 t 所有字符的最短子串,没有则返回 ''。

Constraints: 1 <= len(s), len(t) <= 10^5,含大小写字母。

这是滑动窗口的最终 boss,做不出来不丢人,理解「如何维护 needed 计数」即可。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""
# 先判断是否适合滑动窗口 ：
'''
滑动窗口 剪枝
窗口状态→target
1、如果 (left, right) 满足状态 (target)，
则 (left, right+1…end) 也满足状态。
（遍历时右移 left 指针）
2、如果 (left, right) 不满足状态 (target)，
则 (left+1…right, right) 也不满足状态。
（遍历时右移 right 指针）
'''

#本题
# 如果 (left, right) 满足状态 (s子串中涵盖 t 所有字符)，(left, right+1…end) 也满足状态
# 如果 (left, right) 不满足状态 (s子串中没有涵盖 t 所有字符)，则 (left+1…right, right) 也不满足状态
# 考虑用滑动窗口，这里target可以考虑用hash表存字符和出现次数

def min_window(s: str, t: str) -> str:
    ans = []
    left = 0 
    ss,tt = {},{}

    # 存到哈希表，字符和次数
    for i in t :
        tt[i] = tt.get(i,0) + 1

    for right in range(len(s)) :
        while len(s[left:right]) >= len(t) :
            ss[s[right]] = ss.get(s[right],0) + 1
            #校验t里面的每个字符在不在s子串内：
            for m,n in tt.items() :
                if ss.get(m,0) < n :
                    break #这里不满足子状态，右指针+1
            #符合条件的满足状态，左指针+1，继续遍历判断,同时收集答案
            left += 1
            ans.append(ss)
        continue  #不满足状态,len(s[left:right]) >= len(t),右指针right+1 ，这一行可以去掉   

    

    #满足条件，左指针+1，收集答案     
    #不满足条件，右指针+1 寻找满足条件  



# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert min_window('ADOBECODEBANC', 'ABC') == 'BANC'
    assert min_window('a', 'a') == 'a'
    assert min_window('a', 'aa') == ''      # t 的字符数超过 s
    assert min_window('aa', 'aa') == 'aa'
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
