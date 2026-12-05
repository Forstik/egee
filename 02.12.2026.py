# Введите непустую строку целых чисел.
# Создайте список и получите последний элемент по отрицательному индексу.
# Ответ: одно целое число.
# n = input().split()
# for i in range(len(n)):
#     n[i] = int(n[i])
# print(n[-1])


# Введите строку целых чисел.
# Создайте список и найдите сумму элементов с индексами 0, 2, 4 и так далее через срез.
# Ответ: одно целое число.
# total = 0
# n = input().split()
# for i in range(0,len(n),2):
#     n[i] = int(n[i])
#     if n != 0:
#         n[i] = n[:]
#         total += 1
# print(total)

# len() in/not in +
# my_list = [1,2,2,43,5,34,534,634,6,45,4,7,676,7,47,45,7,467,4,6745,67,6,745,7,45,7,56,57,57]
# test_list = []
# my_list.append(10) #аналог [] + [1]
# for i in my_list:
#     test_list.append(i + 1)
# print(test_list)


# my_list = [1,2,3,4,5,6,7,8,9]
# test_list = []
# test_list.extend(my_list) #расширяет список переданным множеством

#insert
# my_list = [1,2,3,4,5,6,7,8,9]
# my_list.insert(6,[20,30,20]) #вставляет элемент по индексу со сдввигом вправо
# print(my_list)

#remove
# my_list = [1,2,3,4,5,6,7,8,9,10,23,23,23,23,2323,]
# my_list.remove(3) #удаляет элемент по значению

# my_list = [1,2,3,4,5,6,7,8,65,6,74,546,4,6,46,456,4,56,6,456,456,45,645,645,6,56,45,645,6,456,4,65]
# my_list.pop(100)
# print(my_list)


# my_list = [6,56,45,645,6,456,4,65]
# a = my_list.index(4,4,9) #индекс первого вхождения элемента
# print(my_list,a)

# my_list = [6,56,45,645,6,456,4,65]
# print(my_list.count(1)) # возвращает кол эдементов


# my_list = [6,56,45,645,6,456,4,65]
# my_list_cpy = my_list.copy
# my_list_cpy.append(100)
# print(my_list_cpy,my_list)

# my_list = [6,56,45,645,6,456,4,65]
# my_list.clear()
# print(my_list)



# my_list = [6,56,45,645,6,456,4,65]
# my_list.reverse()
# print(my_list)



# max() min() sum()
# my_list = [6,56,45,645,6,456,4,65]
# print(sum(my_list), min(my_list), max(my_list))
# print(max(-10,-20,))

# Введите строку целых чисел, затем целое X.
# Создайте список и добавьте X методом append().
# Ответ: длина полученного списка.
# my_list = "  5".split()
# new_list = []
# for i in my_list:
#     new_list.append(int(i))
# new_list = list(map(int,my_list))
#
# print(len(new_list))
# print(list(map(int,my_list)))

# Введите непустую строку целых чисел, затем допустимый индекс K.
# Методом pop(K) удалите элемент и сохраните его.
# Ответ: удалённое число.
# Данные для ответа:
# В ответе запишите значение, которое получится, если пользователь введёт 7, затем 0.
# Каждое значение вводится с новой строки.
# new_str = input().split()
# k = int(input())
# new_list = []
# for i in new_str:
#     new_list.append(int(i))
# print(new_list.pop(k))

# Введите строку целых чисел, затем X.
# Если X есть в списке, удалите первое вхождение методом remove().
# Если X отсутствует, ничего не меняйте.
# Ответ: сумма оставшихся чисел.
# n = list(map(int,input().split()))
# x = int(input())
# if x in n:
#     n.remove(x)
# print(n)




