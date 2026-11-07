import random
from collections import Counter
from statistics import *

def generate_uniform_list(a, b, length):
   
    input_list = []
    for i in range(length):
        random_number = random.uniform(a, b)
        input_list.append(round(random_number,2)) 
    return input_list


def count_frequencies(input_list):
    counter = Counter(input_list)
    result = dict(counter) 
    return result


a = int(input())
b = int(input())
length = int(input())

data = generate_uniform_list(a, b, length)
print(f"Сгенерированный список: {data}")

frequencies = count_frequencies(data)
print(f"Частотный ряд: {frequencies}")

print('min=',min(data))
print('average=',mean(data))
print('moda=',mode(data))
print('mediana=',median(data))
print('max=',max(data))



