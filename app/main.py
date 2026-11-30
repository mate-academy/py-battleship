from dataclasses import dataclass


@dataclass
class Deck:
    row: int
    column: int
    is_alive: bool = True


class Ship:
    def __init__(
            self,
            start: tuple,
            end: tuple,
            is_drowned: bool = False
    ) -> None:
        self.is_drowned = is_drowned
        if end[0] == start[0]:
            length = abs(end[1] - start[1])
            left = min(end[1], start[1])
            decks = [(start[0], left + i) for i in range(length + 1)]
        elif end[1] == start[1]:
            length = abs(end[0] - start[0])
            bottom = min(end[0], start[0])
            decks = [(bottom + i, start[1]) for i in range(length + 1)]
        self.decks = [Deck(coord[0], coord[1]) for coord in decks]

    def get_deck(self, row: int, column: int) -> Deck:
        for deck in self.decks:
            if (deck.row, deck.column) == (row, column):
                return deck

    def fire(self, row: int, column: int) -> str:
        fired_deck = self.get_deck(row, column)
        if fired_deck.is_alive:
            fired_deck.is_alive = False
            if any(deck.is_alive for deck in self.decks):
                return "Hit!"
            self.is_drowned = True
            return "Sunk!"
        return "Miss!"


class Battleship:
    def __init__(self, ships: list[tuple]) -> None:
        self.field = {}
        for ship in ships:
            ship = Ship(ship[0], ship[1])
            for deck in ship.decks:
                self.field[(deck.row, deck.column)] = ship
        self._validate_field()

    def _validate_field(self) -> None:
        ships = list(self.field.values())

        if len(set(ships)) != 10:
            raise ValueError("There should be 10 ships in the field!")

        condition = {
            "single-deck ships": 4,
            "double-deck ships": 3,
            "three-deck ships": 2,
            "four-deck ship": 1
        }
        current = {ship: 0 for ship in condition}
        for ship in set(ships):
            quantity = ships.count(ship)
            if quantity == 1:
                current["single-deck ships"] += 1
            elif quantity == 2:
                current["double-deck ships"] += 1
            elif quantity == 3:
                current["three-deck ships"] += 1
            elif quantity == 4:
                current["four-deck ship"] += 1
        for ship, quantity in current.items():
            if quantity != condition[ship]:
                raise ValueError(f"There should be {condition[ship]} {ship}!")

        forbidden_cells = set()
        for ship in set(ships):
            cells = set()
            for deck in ship.decks:
                (row, column) = (deck.row, deck.column)
                if (row, column) in forbidden_cells:
                    raise ValueError(
                        f"You've chosen the wrong "
                        f"coordinates {(row, column)}!"
                    )
                cells.update([
                    (row + i, column + j)
                    for i in range(-1, 2)
                    for j in range(-1, 2)
                ])
            forbidden_cells.update(cells)

    def fire(self, location: tuple) -> str:
        if location in self.field:
            return self.field[location].fire(location[0], location[1])
        return "Miss!"

    def print_field(self) -> None:
        battlefield = []
        for row in range(10):
            _row = []
            for column in range(10):
                cell = (row, column)
                if cell in self.field:
                    ship = self.field[cell]
                    deck_is_alive = ship.get_deck(row, column).is_alive
                    if ship.is_drowned:
                        _row.append("x")
                        continue
                    if deck_is_alive:
                        _row.append("□")
                    else:
                        _row.append("*")
                else:
                    _row.append("~")
            battlefield.append("  ".join(_row))
        print("\n".join(battlefield))
