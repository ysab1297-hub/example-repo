def numberlist( numbers: list[int | float], single_integer: int ):
     if not numbers or single_integer < 0:
          return 0


     end_idx = min(single_integer +1, len(numbers))
     return sum(numbers[:end_idx])


example_list = [1, 4, 5, 3, 12, 16]

print(numberlist(example_list, 4))

example_list2 =   [4, 3, 1, 5]
print(numberlist(example_list2, 1))

