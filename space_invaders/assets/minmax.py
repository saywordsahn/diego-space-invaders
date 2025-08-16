
nums = [3, 7, 9, 2, 1, 5, 4, 6, 8, 0]
sum = 0
for num in nums:
    sum += num
print(sum)
biggest = nums[0]
biggest_Index = 0
smallest = nums[0]
Index = -1
for i in range(len(nums)):
    current_num = nums[i]
    Index += 1

    if current_num > biggest:
        biggest = current_num
        biggest_Index += 1
    if current_num < smallest:
        smallest = current_num
    if current_num == 2:
        print(Index)

print(biggest)
print(biggest_Index)
print(smallest)