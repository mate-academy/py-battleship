class Deck:
    def __init__(self, row: int, column: int, is_alive: bool = True) -> None:
        self.row = row
        self.column = column
        self.is_alive = is_alive


class Ship:
    def __init__(
            self,
            start: list[int],
            end: list[int],
            is_drowned: bool = False
    ) -> None:
        self.start = start
        self.end = end
        self.is_drowned = is_drowned
        self.decks = []

        start_row, start_column = start
        end_row, end_column = end

        if start_row == end_row:  # horizontal ship
            for col in range(min(start_column, end_column),
                             max(start_column, end_column) + 1):
                self.decks.append(Deck(start_row, col))
        elif start_column == end_column:  # vertical ship
            for row in range(min(start_row, end_row),
                             max(start_row, end_row) + 1):
                self.decks.append(Deck(row, start_column))

    def get_deck(self, row: int, column: int) -> Deck | None:
        for deck in self.decks:
            if deck.row == row and deck.column == column:
                return deck
        return None

    def fire(self, row: int, column: int) -> bool | None:
        deck = self.get_deck(row, column)
        if deck is None or not deck.is_alive:
            return None
        deck.is_alive = False
        if all(not deck.is_alive for deck in self.decks):
            self.is_drowned = True


class Battleship:
    def __init__(self, ships: list[Ship]) -> None:
        self.field = {}
        self.ships = []
        for start, end in ships:
            ship = Ship(start, end)
            self.ships.append(ship)
            for deck in ship.decks:
                self.field[(deck.row, deck.column)] = ship
        self._validate_field()

    def fire(self, location: tuple) -> str:
        if location not in self.field:
            return "Miss!"
        ship = self.field[location]
        row, column = location
        ship.fire(row, column)
        if ship.is_drowned:
            return "Sunk!"
        return "Hit!"

    def print_field(self) -> None:
        for row in range(10):
            line = []
            for column in range(10):
                if (row, column) not in self.field:
                    line.append("~")
                    continue
                ship = self.field[(row, column)]
                deck = ship.get_deck(row, column)

                if ship.is_drowned:
                    line.append("x")
                elif deck.is_alive:
                    line.append("□")
                else:
                    line.append("*")

            print(" ".join(line))

    def _validate_field(self) -> None:
        if len(self.ships) != 10:
            raise ValueError("The total number of the ships should be 10")
        lengths = {}
        for ship in self.ships:
            length = len(ship.decks)
            lengths[length] = lengths.get(length, 0) + 1
        expected = {
            1: 4,
            2: 3,
            3: 2,
            4: 1,
        }
        if lengths != expected:
            raise ValueError("Invalid fleet composition")
        self._validate_neighbors()

    def _validate_neighbors(self) -> None:
        for position, ship in self.field.items():
            row, col = position
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    if dr == 0 and dc == 0:
                        continue
                    neighbour = (row + dr, col + dc)
                    if neighbour in self.field:
                        other_ship = self.field[neighbour]
                        if other_ship is not ship:
                            raise ValueError(
                                "ships shouldn't be located in the "
                                "neighboring cells (even if cells are "
                                "neighbors by diagonal)"
                            )
