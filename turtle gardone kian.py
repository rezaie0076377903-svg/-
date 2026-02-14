import turtle as t
import random as r
p=r.randint(720,2880)
a=int(input("tedad"))
b=["Red", "Green", "Blue", "Yellow", "Cyan", "Magenta", "Black", "White", "Gray", "Silver",
"Maroon", "Purple", "Navy", "Teal", "Olive", "Lime", "Aqua", "Fuchsia", "Gold", "Silver",
"Indigo", "Violet", "Pink", "Salmon", "Crimson","Orange", "Coral", "Brown", "Beige",
"Khaki", "Tan", "Chocolate", "Sienna", "Lavender",  "SkyBlue", "Azure",
"RoyalBlue","Turquoise","Chartreuse", "LimeGreen", "ForestGreen", "SeaGreen",
"SpringGreen", "DarkGreen", "FireBrick", "Crimson", "Tomato", "OrangeRed", "DarkOrange", "Goldenrod",
"SaddleBrown", "DarkGoldenrod", "Peru", "SandyBrown", "Chocolate", "Moccasin", "Bisque", "PapayaWhip", "Linen", "AntiqueWhite",
"FloralWhite", "Ivory","Gainsboro", "LightGray", "DarkGray", "DimGray", "SlateGray",
"LightSlateGray", "DarkSlateGray", "MidnightBlue", "DodgerBlue", "CornflowerBlue", "DeepSkyBlue", "LightSkyBlue", "LightBlue", "PowderBlue", "PaleTurquoise",
"MintCream", "Honeydew", "LightGreen", "PaleGreen", "DarkOliveGreen", "MediumSeaGreen", "SeaGreen", "DarkCyan", "CadetBlue", "LightSteelBlue",
"RosyBrown", "IndianRed", "LightCoral", "RosyBrown", "Sienna", "DarkRed", "OrangeRed", "Red"]
t.speed(0)
t.right(90)
t.forward(100)
t.left(90)
for i in range(a):
    c = r.choice(b)
    t.color("black",c)
    t.begin_fill()
    t.circle(100,360/a)
    t.left(90)
    t.forward(100)
    t.end_fill()
    t.backward(100)
    t.right(90)
t.hideturtle()
s=t.Turtle()
z=t.Screen()
s.speed(0)
z.tracer(0)
for i in range(p):
    s.color("red")
    s.begin_fill()
    s.forward(7.5)
    s.left(90)
    s.forward(50)
    s.right(90)
    s.forward(7.5)
    s.left(120)
    s.forward(30)
    s.left(120)
    s.forward(30)
    s.left(120)
    s.forward(7.5)
    s.right(90)
    s.forward(50)
    s.left(90)
    s.forward(7.5)
    s.end_fill()
    s.right(1)
    z.update()
    s.clear()
s.color("red")
s.begin_fill()
s.forward(7.5)
s.left(90)
s.forward(50)
s.right(90)
s.forward(7.5)
s.left(120)
s.forward(30)
s.left(120)
s.forward(30)
s.left(120)
s.forward(7.5)
s.right(90)
s.forward(50)
s.left(90)
s.forward(7.5)
s.end_fill()
t.done()
t.done() 
