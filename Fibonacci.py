def fibonacci(num):
    if num <= 1:

        return num
    
    return fibonacci(num-1) + fibonacci(num-2)

def fibonacci_recursive(num):
    for i in range(num):
         print(fibonacci(i), end=" ")
         
fibonacci_recursive (12)        