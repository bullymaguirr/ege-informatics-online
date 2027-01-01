# a = [12,20,34,41,50,64,78,89,910,101,-12,-23,-34,-4,-50]
# Сколько здесь троек и максимальную сумму, которые в сумме делятся на 4
# И РОВНО один элемент заканчивается на 4 и при этом двухзначный
# c = []
# last_digit2 = [x for x in a if abs(x) % 10 == 4 and 9 < abs(x) < 100]
#
# for i in range(len(a)-2):
#     if (a[i] + a[i+1] + a[i+2]) % 4 == 0:
#         if (a[i] in last_digit2) + (a[i+1] in last_digit2) + (a[i+2] in last_digit2) == 1:
#             c.append(a[i] + a[i+1] + a[i+2])
# print(len(c),max(c))

#         usl1 = abs(a[i]) % 10 == 4 and 9 < abs(a[i]) < 100
#         usl2 = abs(a[i+1]) % 10 == 4 and 9 < abs(a[i+1]) < 100
#         usl3 = abs(a[i+2]) % 10 == 4 and 9 < abs(a[i+2]) < 100
#         if usl1 or usl2 or usl3:
#             c.append(a[i] + a[i + 1] + a[i + 2])
# print(len(c), max(c))

# ------------------------------------

# № 33410
# a = [int(x) for x in open('17(1).txt')]
# c = [] # Cюда буду заносить ответы
# a_4 = [x for x in a if abs(x) % 10 == 4 and 999 < abs(x) < 10000]
# for i in range(len(a)-2):
#     if (a[i] in a_4) + (a[i+1] in a_4) + (a[i+2] in a_4) == 1:
#         if (a[i] + a[i+1] + a[i+2]) > max(a_4):
#             c.append(a[i]+a[i+1]+a[i+2])
# print(len(c), max(c))


# a = [2,3,4,5,6,7,8,9,10,100,1001,-550,33,67,-100]
# a_chet = [x for x in a if abs(x) % 100 == 0]
# print(a_chet)

# №31155
# a = [int(x) for x in open('17(1).txt')]
# a_100 = [x for x in a if abs(x) % 100 == 0]
# c = [] # Ответы
# for i in range(len(a) - 1):
#     if a[i] < 0 or a[i+1] < 0:
#         if (a[i] + a[i+1]) < len(a_100):
#             c.append(a[i] + a[i+1])
# print(len(c),max(c))

a = [int(x) for x in open('17(1).txt')]
c = []
a_33 = min([x for x in a if x > 0 and x % 33 == 0])
for i in range(len(a) - 1):
    if a[i] != a[i+1]:
        if abs(a[i] - a[i+1]) % a_33 == 0:
            c.append(a[i] + a[i+1])
print(len(c),max(c))


