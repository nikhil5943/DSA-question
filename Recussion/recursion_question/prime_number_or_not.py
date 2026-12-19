def prime(i, check):
    if i > n :
        if check == 2:
            print("prime")
        else:
            print("not prime")
        return

    if n % i == 0:
        prime(i + 1, check + 1)
    else:
        prime(i + 1, check)

n = 5
prime(1, 0)