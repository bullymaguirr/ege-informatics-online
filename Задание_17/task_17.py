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
a = [int(x) for x in open('17(1).txt')]
c = [] # Cюда буду заносить ответы
a_4 = [x for x in a if abs(x) % 10 == 4 and 999 < abs(x) < 10000]
for i in range(len(a)-2):
    if (a[i] in a_4) + (a[i+1] in a_4) + (a[i+2] in a_4) == 1:
        if (a[i] + a[i+1] + a[i+2]) > max(a_4):
            c.append(a[i]+a[i+1]+a[i+2])
print(len(c), max(c))

a = [int(x) for x in open('17(1).txt')]

def ch(x): return abs(x)%10==4 and 1000<=abs(x)<10000

mx = max( x for x in a if ch(x) )

ans = []

for x,y,z in zip(a,a[1:],a[2:]):
    if ch(x)+ch(y)+ch(z)==1 and x+y+z>mx:
        ans.append(x+y+z)
print(len(ans), max(ans))






