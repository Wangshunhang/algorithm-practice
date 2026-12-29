"""
题号:136
题目:只出现一次的数字
难度:Easy
考点:异或 / 哈希
链接:https://leetcode.cn/problems/single-number/

除某个元素只出现一次外,其余元素都出现两次,找出那个只出现一次的。

Constraints: 1 <= len(nums) <= 3*10^4, -3*10^4 <= nums[i] <= 3*10^4。

进阶:线性时间 + 常数空间(提示:异或)。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def single_number(nums: list[int]) -> int:
    if not nums :
        return 0 
    # hashmap = dict()
    # for m in nums :
    #     if m not in hashmap :
    #         hashmap[m] = 1
    #     else :
    #         hashmap[m] += 1

    #     # 用这个更简洁
    #     # hashmap[m] = hashmap.get(m, 0) + 1 
    # for k,v in hashmap.items() :
    #     if v == 1 :
    #         return k
    
    # 法2
    res = 0
    for n in nums:
        res ^= n
    return res

# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert single_number([2, 2, 1]) == 1
    assert single_number([4, 1, 2, 1, 2]) == 4
    assert single_number([1]) == 1               # 单元素
    assert single_number([-1, -1, 2]) == 2       # 负数
    # assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
