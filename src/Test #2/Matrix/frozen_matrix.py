from matrix import Matrix


class FrozenMatrix(Matrix):
    def __init__(self, size: tuple[int, int], values: list[list[float | int]]) -> None:
        frozen_values = tuple(tuple(row) for row in values)
        super().__init__(size, [list(row) for row in frozen_values])
        self.hash = None

    def __hash__(self) -> int:
        if self.hash is None:
            flattered_matrix = tuple(
                self.values[row][column]
                for row in range(self.size[0])
                for column in range(self.size[1])
            )
            self.hash = hash((self.size, flattered_matrix))
        return self.hash

    def __eq__(self, other):
        if not isinstance(other, (FrozenMatrix, Matrix)):
            return False
        return self.size == other.size and self.values == other.values
