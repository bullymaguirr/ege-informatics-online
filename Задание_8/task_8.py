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
count = 0
for x1 in '123456789':
    for x2 in '0123456789':
        for x3 in '0123456789':
            for x4 in '0123456789':
                s = x1 + x2 + x3 + x4
                # Никакая четная цифра не стоит рядом с четной
                #if s[0] != '0':
                if len(set(s)) == len(s):
                    s = s.replace('0','!').replace('2','!').replace('4','!').replace('6','!').replace('8','!')
                    s = s.replace('1','?').replace('3','?').replace('5','?').replace('7','?').replace('9','?')
                    # Все четные заменил на !
                    # Все нечетные заменил на ?
                    if '!!' not in s:
                        if '??' not in s:
                            count = count + 1
print(count)







