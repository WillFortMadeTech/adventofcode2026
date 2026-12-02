def get_occurrences(input):

    input_split = _str_array_to_int(input.split("\n"))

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


def multiply_three_most_common(input):
    occurrences_array = get_occurrences(input)
    most_common = [[0, float("inf")], [0, float("inf")], [0, float("inf")]]
    print(occurrences_array)

    for item in occurrences_array:
        if item[1] < most_common[0][1]:
            if item[1] < most_common[1][1]:
                if item[1] < most_common[2][1]:
                    most_common.pop(0)
                    most_common.append(item)
                else:
                    most_common[0], most_common[1] = most_common[1], item
            else:
                most_common[0] = item

    print(most_common)
    sum = 1
    found = 0
    for value, count in most_common:
        if value == 0:
            continue
        sum *= value
        found += 1
        if found == 3:
            break
    return sum


def _str_array_to_int(input_arr):
    int_array = []
    for item in input_arr:
        if item != "":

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


with open("input.txt") as f:
    text = f.read()
    print("text", text)
    print(multiply_three_most_common(text))
