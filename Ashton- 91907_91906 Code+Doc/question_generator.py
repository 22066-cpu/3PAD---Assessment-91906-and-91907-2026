import random
from pathlib import Path
from PIL import Image, ImageTk

import random

# GenerateQuestion creates the maths question shown on the GamePage.
# Each level has its own method that builds a random question/answer pair;
# generate_question() just picks which one to call based on the level
# number the player selected in LevelSelect.
class GenerateQuestion:

    # Returns a (question, answer) tuple for the given level.
    # level 1 = Multiplication, level 2 = Algebra, level 3 = Order of Operations.
    def generate_question(self, level):
        if level == 1:
            return self.multiplication()
        elif level == 2:
            return self.algebra()
        elif level == 3:
            return self.order_of_operations()
        else:
            # Guards against an invalid/unset level (e.g. controller.level_selected
            # never being set) instead of silently returning None, which would
            # crash later when GamePage tries to unpack the result.
            raise ValueError(f"Unknown level: {level}")

    # Level 1: simple single-digit-ish multiplication question.
    def multiplication(self):
        num1 = random.randint(3, 10)
        num2 = random.randint(3, 10)
        question = f"{num1} × {num2} ="
        answer = num1 * num2
        return question, answer
    
    def algebra(self):
        # Pick a hidden value for x that the player has to solve for.
        x = random.randint(1, 20)
        operation = random.choice(["add", "sub", "mul"])

        if operation == "add":
            a = random.randint(2, 20)
            result = x + a
            question = f"x + {a} = {result}"
        elif operation == "sub":
            a = random.randint(2, 20)
            result = x - a
            question = f"x - {a} = {result}"
        else:  # mul
            a = random.randint(2, 9)
            result = x * a
            question = f"{a}x = {result}"

        answer = x
        return question, answer

    def order_of_operations(self):
        # Build a 3-number, 2-operator question and evaluate it using
        # proper maths precedence (× before + and -), left to right
        # otherwise. Keep retrying until the answer is non-negative,
        # since the in-game number pad has no minus key.
        while True:
            num1 = random.randint(2, 12)
            num2 = random.randint(2, 12)
            num3 = random.randint(2, 12)
            op1 = random.choice(["+", "-", "×"])
            op2 = random.choice(["+", "-", "×"])
            use_brackets = random.random() < 0.4

            # Small helper used below to apply a single operator to two numbers.
            def apply(a, op, b):
                if op == "+":
                    return a + b
                elif op == "-":
                    return a - b
                else:  # ×
                    return a * b

            if use_brackets:
                # Brackets force the first operation to happen first,
                # overriding normal precedence.
                question = f"({num1} {op1} {num2}) {op2} {num3} ="
                answer = apply(apply(num1, op1, num2), op2, num3)
            else:
                # No brackets: work out which operator (if either) is
                # multiplication, since that has to be evaluated first.
                if op1 == "×" and op2 != "×":
                    answer = apply(apply(num1, op1, num2), op2, num3)
                elif op2 == "×" and op1 != "×":
                    answer = apply(num1, op1, apply(num2, op2, num3))
                else:
                    # Same precedence (or both ×) - evaluate left to right.
                    answer = apply(apply(num1, op1, num2), op2, num3)
                question = f"{num1} {op1} {num2} {op2} {num3} ="

            # Only accept the question if the answer is 0 or higher, since
            # the number pad on GamePage has no way to type a minus sign.
            if answer >= 0:
                return question, answer