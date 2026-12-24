def selection_sort(arr: list) -> list:

    if not(isinstance(arr, list)):
        raise TypeError("Expected a list in selection sort")

    items = arr.copy()
    length = len(items)

    for i in range(length):
        min_index = i
        for j in range(i + 1, length):
            if items[j] < items[min_index]:
                min_index = j
        items[i], items[min_index] = items[min_index], items[i]

    return items


def sift_down(arr: list, heap_size: int, root_idx: int) -> None:
    largest = root_idx
    left = 2 * root_idx + 1
    right = 2 * root_idx + 2

    if left < heap_size and arr[left] > arr[largest]:
        largest = left

    if right < heap_size and arr[right] > arr[largest]:
        largest = right

    if largest != root_idx:
        arr[root_idx], arr[largest] = arr[largest], arr[root_idx]
        sift_down(arr, heap_size, largest)

def heapsort(arr: list) -> list:

    if not(isinstance(arr, list)):
        raise TypeError("Expected a list in selection sort")

    items = arr.copy()
    length = len(items)

    for i in range(length//2, -1, -1):
        sift_down(items, length, i)

    for end in range(length-1,0,-1):
        items[0], items[end] = items[end], items[0]
        sift_down(items, end, 0)

    return items



