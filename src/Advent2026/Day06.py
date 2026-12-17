from collections import defaultdict


class Solution:
    def __init__(self, puzzle_input: str) -> None:
        self._grid = defaultdict[str, set](set)
        for line in puzzle_input.split():
            self._insert_line(line)

    def part_one_answer(self) -> int:
        while len(self._grid) > 1:
            self._peel_layer()
        return int(list[str](self._grid.keys())[0])

    def _insert_line(self, line: str) -> None:
        line = line.split("-")
        connective_node = line[0]
        outer_nodes = line[1].split(",")
        for node in outer_nodes:
            self._grid[connective_node].add(node)
            self._grid[node].add(connective_node)

    def _peel_layer(self) -> None:
        outer_nodes = [node for node in self._grid if len(self._grid[node]) < 4]
        for node in outer_nodes:
            self._remove_node(node)

    def _remove_node(self, node: str) -> None:
        del self._grid[node]
        for k in self._grid.keys():
            try:
                self._grid[k].remove(node)
            except KeyError:
                pass