from tkinter import *
import time
import math

class Arrow:
    def __init__(self, canvas):
        self.canvas = canvas
        self.dot = canvas.create_oval(120, 290, 140, 310, fill='yellow')
        self.angle = 0.0
        self.speed = 0.1

    def draw(self):
        x = 300 + 170 * math.cos(self.angle)
        y = 300 + 170 * math.sin(self.angle)
        self.canvas.moveto(self.dot, x - 10, y - 10)
        self.angle += self.speed
        tk.after(1000, self.draw)


tk = Tk()
tk.wm_attributes('-topmost', 1)
tk.title("Лаборатнорая работа 3.0")
tk.resizable(False, False)

canvas = Canvas(tk, width=600, height=600, bg='grey22')
clock = canvas.create_oval(100, 100, 500, 500, fill='white')
canvas.pack()

arrow = Arrow(canvas)
arrow.draw()

canvas.mainloop()
