def sequential_search(target, items):
# Iterate over the list. If we find the target item, return its index.
    for index in range(len(items)):
        if items[index] == target:
            return index
# If the target item is not found, return None.
    return None
# Example usage:
items_list = [27, -3, 4, 5, 35, 2, 1, -40, 7, 18, 9, -1, 16, 100]
target_item = 9
result = sequential_search(target_item, items_list)
if result is not None:
    print(f"Item {target_item} found at index {result}.")
else:
    print(f"Item {target_item} not found in the list.")