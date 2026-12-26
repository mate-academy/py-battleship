import random


class Deck:
    def __init__(self, row: int, column: int) -> None:
        self.row = row
        self.column = column
        self.is_alive = True


class Ship:
    def __init__(
        self, start: tuple[int, int], end: tuple[int, int]
    ) -> None:
        self.start = start
        self.end = end
        self.decks = []
        row_step = 0
        column_step = 0
        if end[0] != start[0]:
            row_step = 1 if end[0] > start[0] else -1
        if end[1] != start[1]:
            column_step = 1 if end[1] > start[1] else -1
        length = max(
            abs(end[0] - start[0]), abs(end[1] - start[1])
        ) + 1
        for offset in range(length):
            self.decks.append(
                Deck(
                    start[0] + row_step * offset,
                    start[1] + column_step * offset,
                )
            )

    def get_deck(
        self, row: int, column: int
    ) -> Deck | None:
        for deck in self.decks:
            if deck.row == row and deck.column == column:
                return deck
        return None


class Battleship:
    def __init__(self, ships: list[Ship]) -> None:
        self.ships = ships
        self.field = [
            ["~" for _ in range(10)] for _ in range(10)
        ]
        for ship in ships:
            for deck in ship.decks:
                self.field[deck.row][deck.column] = "■"

    def fire(self, row: int, column: int) -> str:
        for ship in self.ships:
            deck = ship.get_deck(row, column)
            if deck is not None:
                deck.is_alive = False
                self.field[row][column] = "☼"
                if all(not item.is_alive for item in ship.decks):
                    return "Sunk!"
                return "Hit!"
        self.field[row][column] = "✕"
        return "Miss!"


def random_battleship() -> Battleship:
    ships = []
    occupied = set()
    for length in (4, 3, 3, 2, 2, 2, 1, 1, 1, 1):
        while True:
            horizontal = random.choice([True, False])
            row = random.randint(0, 9)
            column = random.randint(0, 9)
            end_row = row if horizontal else row + length - 1
            end_column = (
                column + length - 1 if horizontal else column
            )
            if end_row > 9 or end_column > 9:
                continue
            cells = [
                (
                    row + (0 if horizontal else offset),
                    column + (offset if horizontal else 0),
                )
                for offset in range(length)
            ]
            around = {
                (r + dr, c + dc)
                for r, c in cells
                for dr in (-1, 0, 1)
                for dc in (-1, 0, 1)
            }
            if around & occupied:
                continue
            occupied.update(cells)
            ships.append(
                Ship((row, column), (end_row, end_column))
            )
            break
    return Battleship(ships)
