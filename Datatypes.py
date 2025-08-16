import random as rand
# primitive
name = 'Diego'
age = 15
pi = 3.141529265
is_alive = True

# list
nums = []

print(nums)

# for loop
for i in range(10):
    nums.append(i*10)

print(nums)
nums.remove(50)
print(nums)

for num in nums[:]:
    if num == 60:
        nums.remove(60)