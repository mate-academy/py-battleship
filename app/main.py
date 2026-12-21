class Deck:
    def __init__(self, row: int, column: int, is_alive: bool = True) -> None:
        self.row = row
        self.column = column
        self.is_alive = is_alive


class Ship:
    def __init__(
            self,
            start: tuple[int, int],
            end: tuple[int, int],
            is_drowned: bool = False
    ) -> None:
        self.is_drowned = is_drowned
        self.decks = []

        if start[0] == end[0]:
            for i in range(start[1], end[1] + 1):
                self.decks.append(Deck(start[0], i))

        elif start[1] == end[1]:
            for i in range(start[0], end[0] + 1):
                self.decks.append(Deck(i, start[1]))

    def get_deck(self, row: int, column: int) -> Deck | None:
        for deck in self.decks:
            if row == deck.row and column == deck.column:
                return deck

        return None

    def fire(self, row: int, column: int) -> None:
        deck = self.get_deck(row, column)
        if deck is not None:
            deck.is_alive = False

        if all(not deck.is_alive for deck in self.decks):
            self.is_drowned = True


class Battleship:
    def __init__(self, ships: list[tuple]) -> None:
        self.field = {}

        for ship in ships:
            the_ship = Ship(ship[0], ship[1])
            for deck in the_ship.decks:
                location = (deck.row, deck.column)
                if location in self.field:
                    raise ValueError("Duplicate ship location")
                self.field[location] = the_ship

        self._validate_field()

    def fire(self, location: tuple) -> str:
        if location in self.field:
            ship = self.field[location]
            ship.fire(location[0], location[1])
            if ship.is_drowned:
                return "Sunk!"

            return "Hit!"

        return "Miss!"

    def print_field(self) -> None:
        for row in range(0, 10):
            for column in range(0, 10):
                element = "~"

                if (row, column) in self.field:
                    ship = self.field[(row, column)]
                    deck = ship.get_deck(row, column)
                    if ship.is_drowned:
                        element = "x"
                    elif deck is not None:
                        if not deck.is_alive:
                            element = "*"
                        else:
                            element = "□"

                print(element, end=" ")

            print()

    def _validate_field(self) -> None:
        single_deck_ships = 0
        double_deck_ships = 0
        three_deck_ships = 0
        four_deck_ship = 0

        for ship in set(self.field.values()):
            deck_count = len(ship.decks)
            if deck_count == 1:
                single_deck_ships += 1
            elif deck_count == 2:
                double_deck_ships += 1
            elif deck_count == 3:
                three_deck_ships += 1
            elif deck_count == 4:
                four_deck_ship += 1
            else:
                raise ValueError("Invalid deck count")

        if (
            single_deck_ships != 4
            or double_deck_ships != 3
            or three_deck_ships != 2
            or four_deck_ship != 1
        ):
            raise ValueError("Invalid ships count")

        for (row, column), ship in self.field.items():
            for row_dislocation in range(-1, 2):
                for column_dislocation in range(-1, 2):
                    neighbor = (
                        row + row_dislocation, column + column_dislocation
                    )

                    if (
                        neighbor in self.field
                        and self.field[neighbor] is not ship
                    ):
                        raise ValueError("Invalid ship location")
