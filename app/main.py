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
        self.is_drowned = is_drowned
        self.decks = []

        start_row, start_column = start
        end_row, end_column = end

        if start_row != end_row and start_column != end_column:
            raise ValueError("Ship must be horizontal or vertical")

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

    def fire(self, row: int, column: int) -> None:
        deck = self.get_deck(row, column)
        if deck is None or not deck.is_alive:
            return None
        deck.is_alive = False
        if all(not deck.is_alive for deck in self.decks):
            self.is_drowned = True


class Battleship:
    def __init__(self, ships: list) -> None:
        self.field = [[None for _ in range(10)] for _ in range(10)]
        self.ships = []
        for start, end in ships:
            ship = Ship(start, end)
            self.ships.append(ship)
            for deck in ship.decks:
                self.field[deck.row][deck.column] = ship
        self._validate_field()

    def fire(self, location: tuple) -> str:
        row, col = location
        ship = self.field[row][col]
        if ship is None:
            return "Miss!"
        ship.fire(row, col)
        if ship.is_drowned:
            return "Sunk!"
        return "Hit!"

    def print_field(self) -> None:
        for row in range(10):
            line = []
            for column in range(10):
                ship = self.field[row][column]
                if ship is None:
                    line.append("~")
                    continue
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
        for row in range(10):
            for col in range(10):
                ship = self.field[row][col]
                if ship is None:
                    continue
                for dr in (-1, 0, 1):
                    for dc in (-1, 0, 1):
                        if dr == 0 and dc == 0:
                            continue
                        new_row = row + dr
                        new_col = col + dc
                        if not (0 <= new_row < 10 and 0 <= new_col < 10):
                            continue
                        neighbour = self.field[new_row][new_col]
                        if neighbour is not None and neighbour is not ship:
                            raise ValueError(
                                "ships shouldn't be located in the "
                                "neighboring cells (even if cells are "
                                "neighbors by diagonal)"
                            )
