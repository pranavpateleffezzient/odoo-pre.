def character_position():
    test_list = ["geekforgeeks", "is", "best", "for", "geeks"]
    k = 15  # Target index

    str_joined = "".join(test_list)  # Full string without spaces
    target_char = str_joined[k]

    current_index = 0
    for word in test_list:
        if k < current_index + len(word):
            char_index_in_word = k - current_index
            print("Output:", char_index_in_word)
            return
        current_index += len(word)

character_position()
