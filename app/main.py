class Deck:
    def __init__(self, row: int, column: int, is_alive: bool = True) -> None:
        self.row = row
        self.column = column
        self.is_alive = is_alive


class Ship:
    def __init__(self, start: int, end: int, is_drowned: bool = False) -> None:
        self.start = start
        self.end = end
        self.is_drowned = is_drowned
        self.decks = []

        start_row, start_column = start
        end_row, end_column = end
        if start_row == end_row:
            for column in range(start_column, end_column + 1):
                self.decks.append(Deck(start_row, column))

        else:
            for row in range(start_row, end_row + 1):
                self.decks.append(Deck(row, start_column))

    def get_deck(self, row: int, column: int) -> None:
        for deck in self.decks:
            if deck.row == row and deck.column == column:
                return deck
        return None

    def fire(self, row: int, column: int) -> None:
        # Change the `is_alive` status of the deck
        # And update the `is_drowned` value if it's needed
        if self.get_deck(row, column):
            self.get_deck(row, column).is_alive = False
        for i in self.decks:
            if i.is_alive:
                return
        self.is_drowned = True


class Battleship:
    def __init__(self, ships: str) -> None:
        self.field = {}

        for start, end in ships:
            ship = Ship(start, end)

            for deck in ship.decks:
                self.field[(deck.row, deck.column)] = ship

    def fire(self, location: tuple) -> None:
        ship = self.field.get(location)

        if ship is None:
            return "Miss!"

        ship.fire(*location)

        if ship.is_drowned:
            return "Sunk!"

        return "Hit!"
