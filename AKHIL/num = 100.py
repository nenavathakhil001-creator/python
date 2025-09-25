num = 100
while num <= 500:
    count = 0
    i = 1

    while i <= num:
        if num % i == 0:
            count += 1
        i += 1
        if count == 2:

           print (num)
        num += 1