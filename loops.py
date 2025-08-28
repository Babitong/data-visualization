 # """

# # creating even list with list comprehension
# even_list = [num for num in range(10) if num % 2 == 0]
# print (even_list)  

# # metrics
# metrics = [[num * i for num in range (10)]  for i in range(6 ) if i % 2 == 0]
# print(metrics)

# # flating the metrics

# flat_metrics = [numbers for  sublist in (metrics) for numbers in sublist]
# print(flat_metrics)

# """


# # funtion
# def factorial(n):
#     if n == 1:
#         return 1
#     return n * factorial(n-1)

# print(factorial(5))

# # LARGE POWER

# def large_power(base , exponent):
#     power = base ** exponent
#     if power > 5000:
#         print(power)
#         return True
#     else:
#         print(power)
#         return False
    
# print (large_power(10, 5))

# # DIVIDE BY TEN
# def divisible_by_ten(num):
#     result = num % 10
#     if result == 0:
#         print(f"number: {num} is divisible by ten")
#         return True
        

#     else:
#         print(f"number: {num} is not divisible by ten")
#         return False
    
# print(divisible_by_ten(90))







#   DEFINING THE FUNCTION

def two_sum():
    target_sum = 12
    number_arrey = [7,20,0,8,5,9]
    # looping the list in respect to the range
    for number_1 in number_arrey:
        for number_2 in number_arrey:
            # print(number_2)
            #number_2 += 1
            if number_1 + number_2 == target_sum:
                # returning back the index in a list
                return [number_arrey.index(number_1),number_arrey.index(number_2)]
            
    return None
print(two_sum())
            
            
            
            
            
       
        


