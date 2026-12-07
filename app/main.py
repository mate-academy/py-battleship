class Deck:
    def __init__(
            self,
            row: int,
            column: int,
            is_alive: bool = True
    ) -> None:
        self.row = row
        self.column = column
        self.is_alive = is_alive


class Ship:
    def __init__(
        self,
        start: tuple[int, int],
        end: tuple[int, int],
        is_drowned: bool = False,
    ) -> None:
        self.is_drowned = is_drowned
        self.decks: list[Deck] = []
        row_start = min(start[0], end[0])
        row_end = max(start[0], end[0])
        col_start = min(start[1], end[1])
        col_end = max(start[1], end[1])

        for row in range(row_start, row_end + 1):
            for column in range(col_start, col_end + 1):
                self.decks.append(Deck(row, column))

    def get_deck(
            self,
            row: int,
            column: int
    ) -> Deck | None:
        for deck in self.decks:
            if deck.row == row and deck.column == column:
                return deck
        return None

    def fire(
            self,
            row: int,
            column: int
    ) -> str:
        deck = self.get_deck(row, column)
        if deck is None:
            return "Miss!"

        deck.is_alive = False
        if all(not d.is_alive for d in self.decks):
            self.is_drowned = True
            return "Sunk!"

        return "Hit!"


class Battleship:
    FIELD_SIZE = 10
    EXPECTED_FLEET = {4: 1, 3: 2, 2: 3, 1: 4}

    def __init__(
        self,
        ships: list[tuple[tuple[int, int], tuple[int, int]]],
    ) -> None:
        self.field: list[list[Ship | None]] = [
            [None for _ in range(self.FIELD_SIZE)]
            for _ in range(self.FIELD_SIZE)
        ]
        self._ships: list[Ship] = []

        for start, end in ships:
            ship = Ship(start, end)
            self._ships.append(ship)
            for deck in ship.decks:
                if not (
                    0 <= deck.row < self.FIELD_SIZE
                    and 0 <= deck.column < self.FIELD_SIZE
                ):
                    raise ValueError(
                        "Ship coordinates are out of field bounds"
                    )
                if self.field[deck.row][deck.column] is not None:
                    raise ValueError("Ships overlap")
                self.field[deck.row][deck.column] = ship

        self._validate_field()

    def _validate_field(self) -> None:
        fleet_counts: dict[int, int] = {}
        for ship in self._ships:
            size = len(ship.decks)
            fleet_counts[size] = fleet_counts.get(size, 0) + 1

        if fleet_counts != self.EXPECTED_FLEET:
            raise ValueError("Invalid fleet composition")

        for row in range(self.FIELD_SIZE):
            for col in range(self.FIELD_SIZE):
                current_ship = self.field[row][col]
                if current_ship is None:
                    continue

                for d_row in range(
                    max(0, row - 1), min(self.FIELD_SIZE, row + 2)
                ):
                    for d_col in range(
                        max(0, col - 1), min(self.FIELD_SIZE, col + 2)
                    ):
                        neighbor = self.field[d_row][d_col]
                        if (neighbor is not None
                                and neighbor is not current_ship):
                            raise ValueError(
                                "Ships must not touch each other, "
                                "including diagonally"
                            )

    def fire(self, location: tuple[int, int]) -> str:
        row, column = location
        if not (0 <= row < self.FIELD_SIZE and 0 <= column < self.FIELD_SIZE):
            return "Miss!"

        ship = self.field[row][column]
        if ship is None:
            return "Miss!"

        return ship.fire(row, column)
