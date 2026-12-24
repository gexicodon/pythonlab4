from algorithms.errors import EmptyPriorityQueueError


class PriorityQueue:
    __items: list[tuple]

    def __init__(self):
        self.__items = []

    def __len__(self) -> int:
        return len(self.__items)

    def __bool__(self) -> bool:
        return bool(self.__items)

    def push(self, item: tuple) -> None:
        self.__items.append(item)
        cur_idx = len(self) - 1
        cur_parent_idx = (cur_idx - 1) // 2

        while cur_idx > 0 and self.__items[cur_idx][1] < self.__items[cur_parent_idx][1]:
            self.__items[cur_idx], self.__items[cur_parent_idx] = self.__items[cur_parent_idx], self.__items[cur_idx]
            cur_idx = cur_parent_idx
            cur_parent_idx = (cur_idx - 1) // 2

    def pop(self) -> tuple:
        if len(self) == 0:
            raise EmptyPriorityQueueError("Trying to pop an empty priority queue")

        self.__items[0], self.__items[-1] = self.__items[-1], self.__items[0]
        item = self.__items.pop()
        cur_idx = 0
        left_child_idx = 2 * cur_idx + 1
        right_child_idx = 2 * cur_idx + 2

        while left_child_idx < len(self.__items):
            if right_child_idx < len(self.__items):
                side = 'left' if self.__items[left_child_idx][1] <= self.__items[right_child_idx][1] else 'right'
                child_idx = left_child_idx if side == 'left' else right_child_idx
            else:
                child_idx = left_child_idx

            if self.__items[child_idx][1] >= self.__items[cur_idx][1]:
                break

            self.__items[cur_idx], self.__items[child_idx] = self.__items[child_idx], self.__items[cur_idx]

            cur_idx = child_idx
            left_child_idx = 2 * cur_idx + 1
            right_child_idx = 2 * cur_idx + 2

        return item

    def peek(self) -> tuple:
        if len(self) == 0:
            raise EmptyPriorityQueueError("Trying to peek an empty priority queue")

        return self.__items[0]










