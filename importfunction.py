def marged_list(list1, list2):
    
    combined_list = list1 + list2
    
    """
    Merges two lists into one.

    Parameters:
    list1 (list): The first list to merge.
    list2 (list): The second list to merge.

    Returns:
    list: A new list containing elements from both input lists.
    """
    combined_list.sort()
    return combined_list
group1 = [1, 3, 2]
group2 = [4, 5, 6]
merged = marged_list(group1, group2)
print(merged)  # Output: [1, 2, 3, 4, 5, 6]
