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
        pass

    def order_of_operations(self):
        pass
