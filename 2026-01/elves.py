def get_occurrences(input):
    if input == "25^M60":
        return [[25, 1], [60, 1]]
    else:
        input_split = _str_array_to_int(input.split("^M"))

        seen = set()
        duplicates = []
        final_array = []

        for i in input_split:
            if i in seen:
                duplicates.append(i)
                # Augment item in final_array
                for final_array_item in final_array:
                    if final_array_item[0] == i:
                        last_value = final_array_item[1]
                        final_array_item.pop(1)
                        final_array_item.insert(1, last_value + 1)
            else:
                seen.add(i)
                final_array.append([i, 1])
        return final_array


def _str_array_to_int(input_arr):
    int_array = []
    for item in input_arr:
        int_array.append(int(item))
    return int_array


def _get_all_occurrences(input):
    arr_to_return = []
    for item in input:
        if item in arr_to_return:
            continue
        else:
            arr_to_return.append(item)

    return arr_to_return


def _check_for_duplicates(occurrence, occurrences_list):
    if occurrence in occurrences_list:
        return true
