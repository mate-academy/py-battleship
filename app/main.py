import random
from collections import Counter


class Deck:
    def __init__(self, row: int, column: int) -> None:
        self.row = row
        self.column = column
        self.is_alive = True


class Ship:
    def __init__(
        self, start: tuple[int, int], end: tuple[int, int]
    ) -> None:
        if start[0] != end[0] and start[1] != end[1]:
            raise ValueError("Ship must be horizontal or vertical")
        row_step = (end[0] > start[0]) - (end[0] < start[0])
        column_step = (end[1] > start[1]) - (end[1] < start[1])
        length = max(abs(end[0] - start[0]), abs(end[1] - start[1])) + 1
        self.decks = [
            Deck(
                start[0] + row_step * index,
                start[1] + column_step * index,
            )
            for index in range(length)
        ]

    def get_deck(self, row: int, column: int) -> Deck | None:
        for deck in self.decks:
            if deck.row == row and deck.column == column:
                return deck
        return None

    def is_drowned(self) -> bool:
        return all(not deck.is_alive for deck in self.decks)

    def fire(self, row: int, column: int) -> str:
        deck = self.get_deck(row, column)
        if deck is None or not deck.is_alive:
            return "Miss!"
        deck.is_alive = False
        if self.is_drowned():
            return "Sunk!"
        return "Hit!"


class Battleship:
    def __init__(
        self,
        ships: list[tuple[tuple[int, int], tuple[int, int]]],
    ) -> None:
        self.ships = [Ship(start, end) for start, end in ships]
        self._validate_field()
        self.field: list[list[Ship | None]] = [
            [None] * 10 for _ in range(10)
        ]
        for ship in self.ships:
            for deck in ship.decks:
                self.field[deck.row][deck.column] = ship

    def _validate_field(self) -> None:
        lengths = Counter(len(ship.decks) for ship in self.ships)
        if lengths != Counter({4: 1, 3: 2, 2: 3, 1: 4}):
            raise ValueError("Invalid fleet composition")
        occupied: set[tuple[int, int]] = set()
        for ship in self.ships:
            for deck in ship.decks:
                if not (0 <= deck.row < 10 and 0 <= deck.column < 10):
                    raise ValueError("Ship is out of the field")
                for row in range(deck.row - 1, deck.row + 2):
                    for column in range(
                        deck.column - 1, deck.column + 2
                    ):
                        if (row, column) in occupied:
                            raise ValueError(
                                "Ships must not touch each other"
                            )
            for deck in ship.decks:
                occupied.add((deck.row, deck.column))

    def print_field(self) -> None:
        for row in range(10):
            cells = []
            for column in range(10):
                ship = self.field[row][column]
                if ship is None:
                    cells.append("~")
                else:
                    deck = ship.get_deck(row, column)
                    if deck is not None and deck.is_alive:
                        cells.append("■")
                    elif ship.is_drowned():
                        cells.append("☼")
                    else:
                        cells.append("□")
            print(" ".join(cells))

    def fire(self, location: tuple[int, int]) -> str:
        row, column = location
        if not (0 <= row < 10 and 0 <= column < 10):
            return "Miss!"
        ship = self.field[row][column]
        if ship is None:
            return "Miss!"
        return ship.fire(row, column)


def random_battleship() -> Battleship:
    ships: list[tuple[tuple[int, int], tuple[int, int]]] = []
    blocked: set[tuple[int, int]] = set()
    for length in (4, 3, 3, 2, 2, 2, 1, 1, 1, 1):
        while True:
            horizontal = random.choice([True, False])
            if horizontal:
                row = random.randint(0, 9)
                column = random.randint(0, 10 - length)
                cells = [
                    (row, column + index) for index in range(length)
                ]
            else:
                row = random.randint(0, 10 - length)
                column = random.randint(0, 9)
                cells = [
                    (row + index, column) for index in range(length)
                ]
            if any(cell in blocked for cell in cells):
                continue
            ships.append((cells[0], cells[-1]))
            for cell_row, cell_column in cells:
                for near_row in range(cell_row - 1, cell_row + 2):
                    for near_column in range(
                        cell_column - 1, cell_column + 2
                    ):
                        blocked.add((near_row, near_column))
            break
    return Battleship(ships)
