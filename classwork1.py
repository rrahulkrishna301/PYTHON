      
import random

apple_juice_in_litres = 15.5
orange_juice_in_litres = 20
grape_juice_in_litres = 10.25

total_volume_sold = apple_juice_in_litres + orange_juice_in_litres + grape_juice_in_litres

print('the sum of {0}, {1} and {2} is {3}'.format(
    apple_juice_in_litres,
    orange_juice_in_litres,
    grape_juice_in_litres,
    total_volume_sold
))

conv_int_value = int(total_volume_sold)
print(conv_int_value)

conv_str_value = str(total_volume_sold)
print('the float value being converted into string is', conv_str_value)

bonus_litres = random.randint(5, 10)
print('the random bonus value is',bonus_litres)
final_total = total_volume_sold + bonus_litres
print('final total with bonus is', final_total)