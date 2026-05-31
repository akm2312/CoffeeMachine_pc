from turtle import Turtle
ALIGNMENT = "center"
FONT = ("Arial", 20, "normal")
class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.color("White")
        self.penup()
        self.hideturtle()
        self.goto(0, 270)
        #self.shape("")
        self.num = 0

        self.update_score()

    def update_score(self):
        self.write(f"Score = {self.num}", align= ALIGNMENT, font= FONT)
    def trigger_increment(self):
        self.num += 1
        self.clear()
        self.update_score()
    def game_over(self):
        self.goto(0, 0)
        self.write("Score = GAME OVER", align=ALIGNMENT, font=FONT)