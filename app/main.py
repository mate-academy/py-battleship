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

        self._validate_field()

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

        if not (
            0 <= start_row < self.FIELD_SIZE
            and 0 <= start_column < self.FIELD_SIZE
            and 0 <= end_row < self.FIELD_SIZE
            and 0 <= end_column < self.FIELD_SIZE
        ):
            raise ValueError("Ship is outside the field")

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

    def _validate_field(self) -> None:
        if len(self.ships) != 10:
            raise ValueError(
                "The field must contain exactly 10 ships"
            )

        expected_ship_sizes = {
            1: 4,
            2: 3,
            3: 2,
            4: 1,
        }

        actual_ship_sizes = {
            1: 0,
            2: 0,
            3: 0,
            4: 0,
        }

        for ship in self.ships:
            ship_size = len(ship["decks"])

            if ship_size not in actual_ship_sizes:
                raise ValueError(
                    "Ship has an invalid number of decks"
                )

            actual_ship_sizes[ship_size] += 1

        if actual_ship_sizes != expected_ship_sizes:
            raise ValueError(
                "Invalid fleet composition"
            )

        for index, ship in enumerate(self.ships):
            for other_ship in self.ships[index + 1:]:
                if self._ships_are_neighbors(
                    ship["decks"],
                    other_ship["decks"],
                ):
                    raise ValueError(
                        "Ships cannot occupy neighboring cells"
                    )

    @staticmethod
    def _ships_are_neighbors(
        first_ship: set,
        second_ship: set
    ) -> bool:
        for first_row, first_column in first_ship:
            for second_row, second_column in second_ship:
                row_distance = abs(
                    first_row - second_row
                )
                column_distance = abs(
                    first_column - second_column
                )

                if (
                    row_distance <= 1
                    and column_distance <= 1
                ):
                    return True

        return False

    def print_field(self) -> None:
        for row in self.field:
            print(" ".join(row))
