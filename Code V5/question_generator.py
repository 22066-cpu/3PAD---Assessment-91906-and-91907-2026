import random
from pathlib import Path
from PIL import Image, ImageTk

import random

class GenerateQuestion:

    def generate_question(self, level):
        if level == 1:
            return self.multiplication()
        elif level == 2:
            return self.algebra()
        elif level == 3:
            return self.order_of_operations()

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
                if op1 == "×" and op2 != "×":
                    answer = apply(apply(num1, op1, num2), op2, num3)
                elif op2 == "×" and op1 != "×":
                    answer = apply(num1, op1, apply(num2, op2, num3))
                else:
                    # Same precedence (or both ×) - evaluate left to right.
                    answer = apply(apply(num1, op1, num2), op2, num3)
                question = f"{num1} {op1} {num2} {op2} {num3} ="

            if answer >= 0:
                return question, answer