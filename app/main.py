class Battleship:
    FIELD_SIZE = 10

    def __init__(self, ships: list[tuple]) -> None:
        self.ships = []
        self.field = [
            ["~"] * self.FIELD_SIZE
            for _ in range(self.FIELD_SIZE)
        ]

        for start, end in ships:
            decks = self._get_ship_cells(start, end)

            ship = {
                "decks": set(decks),
                "hits": set(),
            }

            self.ships.append(ship)

            for row, column in decks:
                self.field[row][column] = "□"

    def fire(self, ceil: tuple[int, int]) -> str:
        row, column = ceil

        for ship in self.ships:
            if ceil not in ship["decks"]:
                continue

            ship["hits"].add(ceil)

            if ship["hits"] == ship["decks"]:
                for deck_row, deck_column in ship["decks"]:
                    self.field[deck_row][deck_column] = "x"

                return "Sunk!"

            self.field[row][column] = "*"
            return "Hit!"

        return "Miss!"

    def _get_ship_cells(
        self,
        start: tuple[int, int],
        end: tuple[int, int]
    ) -> list[tuple[int, int]]:
        start_row, start_column = start
        end_row, end_column = end

        if start_row == end_row:
            first_column = min(start_column, end_column)
            last_column = max(start_column, end_column)

            return [
                (start_row, column)
                for column in range(
                    first_column,
                    last_column + 1
                )
            ]

        if start_column == end_column:
            first_row = min(start_row, end_row)
            last_row = max(start_row, end_row)

            return [
                (row, start_column)
                for row in range(
                    first_row,
                    last_row + 1
                )
            ]

        raise ValueError(
            "Ships must be horizontal or vertical"
        )

    def print_field(self) -> None:
        for row in self.field:
            print(" ".join(row))
