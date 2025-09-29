number_input = input("Enter a whole number: ").strip()
try:
    num = int(number_input)
    t = num
except ValueError:
    exit()
if num < 0:
    num = abs(num)
    t = abs(t)
numLen = 0
if t == 0:
    numLen = 1
else:
    while t > 0:
        numLen = numLen + 1
        t = t // 10
midOne = 1
midTwo = 1
chk = 0
prod = 0
if numLen % 2 != 0:
    target_index_1 = numLen // 2
    target_index_2 = numLen // 2
else:
    target_index_1 = numLen // 2 - 1
    target_index_2 = numLen // 2
temp_num = num
while temp_num > 0:
    rem = temp_num % 10

    if chk == target_index_1:
        midOne = rem
    elif chk == target_index_2:
        midTwo = rem

    temp_num = temp_num // 10
    chk = chk + 1
prod = midOne * midTwo

print(prod)
