"""
题号:15
题目:三数之和
难度:Medium
考点:排序 + 双指针
链接:https://leetcode.cn/problems/3sum/

找出所有和为 0 的三元组(不能重复)。

Constraints: 3 <= len(nums) <= 3000, -10^5 <= nums[i] <= 10^5。

关键点:排序 + 固定第一个数 + 双指针;注意去重逻辑。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def three_sum(nums: list[int]) -> list[int]:
    nums.sort()
    res = []
    n = len(nums) 
    for i in range(n) :
        if nums[i] > 0 : #如果当前第一个数已经大于 0，后面数字更大，三数之和不可能为 0，直接退出循环
            break
        if i > 0 and nums[i] == nums[i-1] : # 和前一个数相等，跳过，避免重复三元组
            continue
        left = i + 1
        right = n - 1 
        while left < right :
            s = nums[i] + nums[left] + nums[right]
            if s == 0 :
                res.append((nums[i],nums[left],nums[right]))
                # 跳过左指针后面重复的值，防止重复答案
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                # +1
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
            #已经匹配到的情况下双指针同时后移动一位        
                left += 1
                right -= 1
            elif s < 0 :    # 和太小，需要更大值，左指针右移
                left += 1
            else :
                # 和太大，需要更小值，右指针左移
                right -= 1                
    return res


print(three_sum([-1, 0, 1, 2, -1, -4]))
        
        



# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert sorted(three_sum([-1, 0, 1, 2, -1, -4])) == [(-1, -1, 2), (-1, 0, 1)]
    assert three_sum([0, 1, 1]) == []
    assert three_sum([0, 0, 0]) == [(0, 0, 0)]
    assert three_sum([1, 2, -2, -1]) == []          # 无答案
    # assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
