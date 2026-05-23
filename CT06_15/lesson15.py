import turtle

window = turtle.Screen()
window.setup(1920, 1080)
t = turtle.Turtle()


#Drawing code
t.seth(0)
t.pendown()
t.speed(0)
colours = ["#e81010", "#e88c0d", "#f1dd01e2", "#37e714", "#23b1d4","#7f22d5"]
t.color("#e81010")
# Square
# for j in range(36):
#     for i in range(4):
#         t.forward(50)
#         t.right(90)
#     t.forward(10)
#     t.right(10)

# Triangle

# for j in range(36):
#     for i in range(4):
#         t.forward(50)
#         t.right(120)
#     t.forward(10)
#     t.right(10)

# Pentagon
# for j in range(36):
#     for i in range(4):
#         t.forward(50)
#         t.right(72)
#     t.forward(10)
#     t.right(10)

# Hexagon
# for j in range(36):
#     for i in range(4):
#         t.forward(50)
#         t.right(60)
#     t.forward(10)
#     t.right(10)

# Cicle
# for j in range(360):
#     for i in range(4):
#         t.forward(1)
#         t.right(1)
#     t.forward(10)
#     t.right(1)

# Star
for j in range(36):
    for i in range(4):
        t.forward(100)
        t.right(144)
    t.forward(20)
    t.right(5) 


turtle.done()