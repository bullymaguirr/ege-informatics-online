# Списочное выражение
# a = [1,2,3,4,5,6,7,8,9,10]
# new_a = []
# for i in a:
#     if i % 2 == 0:
#         new_a.append(i)
# print(new_a)
#
# new_a = [i for i in a if i % 2 == 0]
# print(new_a)


#№ 33402
# c = 0
# for line in open('9(1).txt'):
#     a = [int(i) for i in line.split()]
#     p2 = [x for x in a if a.count(x) == 2]
#     p1 = [x for x in a if a.count(x) == 1]
#     if len(p2) == 4 and len(p1) == 3:
#         if ((min(p1)+max(p1)) // 2) < max(p2):
#             c = c + 1
# print(c)

# № 31147
# c = 0
# for line in open('9(1).txt'):
#     a = [int(i) for i in line.split()]
#     p1 = [x for x in a if a.count(x) == 1]
#     # if len(a) == len(set(a)):
#     #     print(a)
#     if len(p1) == 6:
#         a.sort()
#         if 2 * (a[0] + a[1] + a[2]) < (a[3] + a[4] + a[5]):
#             print(c)
#№ 25348
# c = 0
# for line in open('9(1).txt'):
#     a = [int(i) for i in line.split()]
#     p3 = [x for x in a if a.count(x) == 3]
#     p1 = [x for x in a if a.count(x) == 1]
#     if len(p3) == 3 and len(set(a)) == 5:
#         if a.count(max(a)) == 1:
#             c += 1
# print(c)


# a = [-676 -816 661 339 -916 -916 -916]
# p3 = [-916,-916,-916]
# p1 = [-676,-816, 661, 339]
# 'Максимальное число не повторяется.'


# № 24889
c = 0
for line in open('9(1).txt'):
    a = [int(i) for i in line.split()]
    max_a = max(a) # Максимальное число
    p1 = [x for x in a if a.count(x) == 1]
    p_max = [x for x in a if x == max_a]
    if (len(p_max) == 3 and len(p1) == 5) or (len(p_max) == 4 and len(p1) == 4):
        p1.sort()
        if max(p1) + min(p1) <= sum(p1) - max(p1) - min(p1):
            c += 1
        # if len(p1) == 4:
        #     if p1[0] + p1[-1] <= p1[1] + p1[2]:
        #         c += 1
        # elif len(p1) == 5:
        #     if p1[0] + p1[-1] <= p1[1] + p1[2] + p1[3]:
        #         c += 1
print(c)






