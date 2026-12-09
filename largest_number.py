def largenumber(numberlist):
    if not numberlist:
        return 0

    max_num = numberlist[0]

    for num in numberlist:
        if num > max_num:
            max_num = num

    return max_num

print(largenumber([1,4, 5, 3]))
print(largenumber([3,1,6,8,2,4,5]))



    