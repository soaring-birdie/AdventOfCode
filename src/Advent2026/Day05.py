class Solution:
    def __init__(self, puzzle_input: str):
        self._DEFAULT_STATE = "0"
        self._MULTIPLY = "*"
        self._DIVIDE = "/"
        self._CONVERT = "->"
        self._OCTAL = "oct"
        self._OCTAL_BASE = 8
        self._BACKSPACE = "bksp"
        self._instructions = puzzle_input.split(" ")


    def _execute_instruction(self, display: str, instruction: str) -> str:
        instruction = instruction[1:-1]
        if instruction == self._BACKSPACE:
            return self._backspace(display)
        elif instruction == self._OCTAL:
            return self._octify(display)
        elif instruction[0] == self._MULTIPLY:
            return self._multiply(display, multiplier=instruction[1:])
        elif instruction[0] == self._DIVIDE:
            return self._divide(display, divisor=instruction[1:])
        elif instruction[1:-1] == self._CONVERT:
            return self._convert(display, target=instruction[0], change_to=instruction[-1])
        else:
            return self._standard_press(display, pressed=instruction)


    def _standard_press(self, display: str, pressed: str) -> str:
        if not display == self._DEFAULT_STATE:
            return display + pressed
        else:
            return pressed


    def _multiply(self, display: str, multiplier: str) -> str:
        return str(int(display) * int(multiplier))


    def _divide(self, display: str, divisor: str) -> str:
        return str(int(display) // int(divisor))


    def _convert(self, display: str, target: str, change_to: str) -> str:
        return display.replace(target, change_to)


    # Can be replaced by using np.base_repr()
    def _change_base(self, num: int, new_base: int) -> int:
        """ Converts num from base-10 to new_base """
        if num == 0:
            return 0

        result = ""
        while num > 0:
            result += str(num % new_base)
            num //= new_base
        return int("".join(result[::-1]))


    def _octify(self, display: str) -> str:
        return str(self._change_base(num=int(display), new_base=self._OCTAL_BASE))


    def _backspace(self, display: str) -> str:
        if display == self._DEFAULT_STATE or len(display) == 1:
            return self._DEFAULT_STATE
        else:
            return display[:-1]


    # Can be replaced by itertools.combinations
    # Probably not a necessary function
    def _get_combinations(self, arr: list) -> list[list]:
        combinations = []
        for window_len in range(1, len(arr) + 1):
            for i in range(len(arr)):
                combinations.append(arr[i:i + window_len])
        return combinations


    def part_one_answer(self) -> int:
        results = set()
        display = self._DEFAULT_STATE
        for i in self._instructions:
            first_instruction = self._execute_instruction(display, instruction=i)
            for j in self._instructions:
                second_instruction = self._execute_instruction(first_instruction, instruction=j)
                for k in self._instructions:
                    third_instruction = self._execute_instruction(second_instruction, instruction=k)
                    results.add(int(third_instruction))
        return sum(results)


    def part_two_answer(self, puzzle_input: str) -> int:
        pass