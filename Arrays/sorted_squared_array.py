def sortedSquaredArray(array):
    result = [0] * len(array)
    left, right = 0, len(array) - 1

    for i in range(len(array) - 1, -1, -1):
        if abs(array[left]) > abs(array[right]):
            result[i] = array[left] ** 2
            left += 1
        else:
            result[i] = array[right] ** 2
            right -= 1

    return result
