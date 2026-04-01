def fun_sum(a) :
    sum = 0
    while a > 0 :
        k = a % 10
        sum += k
        a = a // 10
    return sum

fun_sum(23456)
