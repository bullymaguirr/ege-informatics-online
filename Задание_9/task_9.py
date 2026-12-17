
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
c = 0
for line in open('9(1).txt'):
    c = c + 1
    a = [int(i) for i in line.split()]
    p1 = [x for x in a if a.count(x) == 1]
    # if len(a) == len(set(a)):
    #     print(a)
    if len(p1) == 6:
        a.sort()
        if 2 * (a[0] + a[1] + a[2]) < (a[3] + a[4] + a[5]):
            print(c)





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