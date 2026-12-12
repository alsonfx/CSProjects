def countdiv(a, b, k):
    count = 0
    for i in range(a, b+1):
        if i%k==0:
            count += 1
    return count

print(countdiv(6, 11, 2))
