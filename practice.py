def sum_numbers(*args):
    
    if not args:
        return 0
    
    return sum(args)



user_input = input("اعداد را با فاصله وارد کن: ")


numbers = [int(x) for x in user_input.split()]


print(sum_numbers(*numbers))
