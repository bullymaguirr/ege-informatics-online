# № 31505
# count = 0
# for x1 in 'АЕКНТЦ':
#     for x2 in 'АЕКНТЦ':
#         for x3 in 'АЕКНТЦ':
#             for x4 in 'АЕКНТЦ':
#                 for x5 in 'АЕКНТЦ':
#                     count = count + 1 # Номер строки
#                     s = x1 + x2 + x3 + x4 + x5
#                     if count % 2 == 0:
#                         if s[0] not in 'АЕК':
#                             if s.count('Т') >= 1:
#                                 print(count, s)


# Та же задача, но БЕЗ повторяющихся символов.
# count = 0
# for x1 in 'АЕКНТЦ':
#     for x2 in 'АЕКНТЦ':
#         for x3 in 'АЕКНТЦ':
#             for x4 in 'АЕКНТЦ':
#                 for x5 in 'АЕКНТЦ':
#                     s = x1 + x2 + x3 + x4 + x5
#                     if len(set(s)) == len(s): # Символы различные
#                         if s[0] not in 'АЕК':
#                             count = count + 1  # Номер строки
#                             print(count, s)
# № 21894
# count = 0
# for x1 in '123456789':
#     for x2 in '0123456789':
#         for x3 in '0123456789':
#             for x4 in '0123456789':
#                 s = x1 + x2 + x3 + x4
#                 # Никакая четная цифра не стоит рядом с четной
#                 #if s[0] != '0':
#                 if len(set(s)) == len(s):
#                     s = s.replace('0','!').replace('2','!').replace('4','!').replace('6','!').replace('8','!')
#                     s = s.replace('1','?').replace('3','?').replace('5','?').replace('7','?').replace('9','?')
#                     # Все четные заменил на !
#                     # Все нечетные заменил на ?
#                     if '!!' not in s:
#                         if '??' not in s:
#                             count = count + 1
# print(count)


# Повторяющиеся символы
# c = 0
# for x1 in 'АБВ':
#     for x2 in 'АБВ':
#         for x3 in 'АБВ':
#             for x4 in 'АБВ':
#                 s = x1 + x2 + x3
#                 c = c + 1
#                 print(x1,x2,x3,x4)
# print(c)

# Символы НЕ повторяются

# c = 0
# for x1 in 'АБВ':
#     for x2 in 'АБВ':
#         for x3 in 'АБВ':
#             #for x4 in 'АБВ':
#             s = x1 + x2 + x3
#             if len(s) == len(set(s)): # Разные символы
#                 print(s)


from itertools import *
# c = 0
# for x in product('АБВ',repeat = 4):
#     s = ''.join(x)
#     c = c + 1
# print(c)

# c = 0
# for x in permutations('АБВ',3):
#     s = ''.join(x)
#     c = c + 1
#     print(s)
# print(c)

# c = 0
# answer = 0
# for x in product('АЖИМНУЧ', repeat = 6):
#     s = ''.join(x)
#     c = c + 1
#     if c % 2 == 0: # Четный номер
#         if s[0] != 'Ж' and s.count('Ч') <= 1:
#             answer = answer + 1
# print(answer)

c = 0
a = '0123456789ABCDEFG'
for x in permutations(a, r = 6):
    s = ''.join(x)
    if s[0] != '0':
        s = s.replace('0',"!").replace('2',"!").replace('4','!').replace('6','!').replace('8','!').replace('A','!').replace('C','!').replace('E','!').replace('G','!')
        s = s.replace('1',"?").replace('3',"?").replace('5','?').replace('7','?').replace('9','?').replace('B','?').replace('D','?').replace('F','?')
        if '!!!' not in s:
            if '???' not in s:
                c = c + 1
print(c)
# 4112640 3873408
