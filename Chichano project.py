import math
import time
import turtle

# ---------------------------------------------------------------- setup
screen = turtle.Screen()
screen.setup(960, 620) #creates the canvas dimensions
screen.title("The Big Wall") #self-explanatory
screen.bgcolor("#f7c98b")  # dusk sky
screen.tracer(0)

scenery = turtle.Turtle(visible=False) #makes it so dat lil stick is invisible
scenery.speed(0)
scenery.penup()

actors = turtle.Turtle(visible=False)  # redrawn every frame
actors.speed(0)
actors.penup()

wall_left, wall_right = 140, 195 #adjusts wall
wall_bottom, wall_top = -250, 175
Peoples_feet = -195 #directs where them peoples walk :thumbs up

#Function to create rectangle
def rect(t, x, y, w, h, fill, outline=None, width=1):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.fillcolor(fill)
    t.pencolor(outline if outline else fill)
    t.pensize(width)
    t.pendown()
    t.begin_fill()
    for side in (w, h, w, h):
        t.forward(side)
        t.left(90)
    t.end_fill()
    t.penup()

#function to create circle
def circle_at(t, x, y, r, fill, outline=None):
    t.penup()
    t.goto(x, y - r)
    t.setheading(0)
    t.fillcolor(fill)
    t.pencolor(outline if outline else fill)
    t.pendown()
    t.begin_fill()
    t.circle(r)
    t.end_fill()
    t.penup()

#function to create a polygon
def polygon(t, points, fill, outline=None):
    t.penup()
    t.goto(points[0])
    t.fillcolor(fill)
    t.pencolor(outline if outline else fill)
    t.pendown()
    t.begin_fill()
    for p in points[1:]:
        t.goto(p)
    t.goto(points[0])
    t.end_fill()
    t.penup()

#function to create lines
def line(t, p1, p2, color, width):
    t.penup()
    t.goto(p1)
    t.pencolor(color)
    t.pensize(width)
    t.pendown()
    t.goto(p2)
    t.penup()


# creates scenery
def draw_sky_and_hills():
    circle_at(scenery, -330, 200, 55, "#ffe27a")  # da sun
    # left dusty hills
    circle_at(scenery, -400, -150, 230, "#c9a46a")
    circle_at(scenery, -150, -190, 200, "#bf9a60")
    # right green hills
    circle_at(scenery, 420, -150, 250, "#7fbf6a")
    circle_at(scenery, 700, -170, 330, "#5fa854")
    circle_at(scenery, 300, -200, 190, "#6fb55f")


def draw_path():
    # left path
    rect(scenery, -480, -250, 620, 120, "#b08a5a")
    # right path
    rect(scenery, wall_right, -250, 480 - wall_right, 120, "#d8b98a")
    # path dashes
    for x in range(-460, 130, 70):
        rect(scenery, x, -195, 30, 5, "#9a7648")
    for x in range(wall_right + 25, 470, 70):
        rect(scenery, x, -195, 30, 5, "#c2a275")


def draw_right_side_details():
    # tree
    rect(scenery, 330, -130, 16, 90, "#6b4423")
    circle_at(scenery, 338, -20, 45, "#2f7d32")
    circle_at(scenery, 310, -40, 30, "#2f7d32")
    circle_at(scenery, 368, -40, 30, "#2f7d32")
    # little house
    rect(scenery, 235, -125, 70, 55, "#f2e3c6", "#8a7a5a", 2)
    polygon(scenery, [(225, -70), (270, -30), (315, -70)], "#b5483a", "#7d2f25")
    rect(scenery, 260, -125, 18, 30, "#7a5230")
    rect(scenery, 243, -105, 14, 14, "#8fd3ff", "#555", 1)


def draw_wall(): #draws da wall
    brick_height, brick_width = 25, 27.5
    row = 0
    y = wall_bottom
    while y < wall_top: #this while loop makes it so the bricks lines are random (kinda)
        offset = 0 \
        if row % 2 == 0 \
        else brick_width / 2
        h = min(brick_height, wall_top - y)
        x = wall_left - offset
        while x < wall_right: #Ts checks what to shade
            x0 = max(x, wall_left)
            x1 = min(x + brick_width, wall_right)
            if x1 - x0 > 1:
                shade = ["#a14b3b", "#9a4435", "#a85542"][(row + int(x)) % 3]
                rect(scenery, x0, y, x1 - x0, h, shade, "#5c2a20", 1)
            x += brick_width
        y += brick_height
        row += 1


# cracks: lists of points (zigzag). Light shines through them.
CRACKS = [
    [(wall_left, -60), (152, -40), (160, -62), (170, -30), (178, -52), (wall_right, -20)],
    [(165, 60), (160, 30), (172, 5), (163, -15), (170, -45)],
    [(wall_left, 110), (150, 95), (158, 112), (170, 90), (180, 105), (wall_right, 85)],
    [(175, -140), (168, -115), (178, -95), (170, -75)],
    [(155, 150), (162, 132), (153, 118)],
]


def draw_cracks():
    for crack in CRACKS:
        #glowing light behind the crack
        scenery.penup()
        scenery.goto(crack[0])
        scenery.pencolor("#fff3a8")
        scenery.pensize(6)
        scenery.pendown()
        for p in crack[1:]:
            scenery.goto(p)
        scenery.penup()
        #dark crack edge
        scenery.goto(crack[0])
        scenery.pencolor("#2b1a14")
        scenery.pensize(2)
        scenery.pendown()
        for p in crack[1:]:
            scenery.goto(p)
        scenery.penup()
        #bright core
        scenery.goto(crack[0])
        scenery.pencolor("#ffffff")
        scenery.pensize(1)
        scenery.pendown()
        for p in crack[1:]:
            scenery.goto(p)
        scenery.penup()
    #a few fallen bits of brick at the base
    for bx, by in [(130, -243), (118, -246), (205, -243), (212, -246)]:
        rect(scenery, bx, by, 8, 5, "#8c3f31", "#5c2a20")

#combines the functions and places them into the canvas
def draw_scene():
    draw_sky_and_hills()
    draw_path()
    draw_right_side_details()
    draw_wall()
    draw_cracks()


#draws the people
def draw_person(t, x, h, phase, shirt, pants, skin="#e0ac81", hair="#2b1d14",
                dress=False, suitcase=False, backpack=False, hold_hand_of=None):
    """Draws a stick-ish person. x = horizontal position, h = height."""
    swing = math.sin(phase) * 28 #produces the swing by having the returning the sine of phase, which makes the swing range go between -28 and +28
    hip_y = Peoples_feet + h * 0.45 #ensures proper porportions
    shoulder_y = Peoples_feet + h * 0.80 #same thing
    leg_len = h * 0.45
    arm_len = h * 0.33
    r = h * 0.11
    bob = abs(math.sin(phase)) * 2 #returns the aboslute value of za number
    hip_y += bob #+= takes hip_y adds it with bob then checks if hip_y + bob = hip_y
    shoulder_y += bob #same thing

    # legs yay
    for a in (swing, -swing):
        ex = x + leg_len * math.sin(math.radians(a))
        ey = hip_y - leg_len * math.cos(math.radians(a))
        line(t, (x, hip_y), (ex, ey), pants, max(3, h * 0.06)) #controls legs width
        # shoe
        rect(t, ex - 1, ey - 3, h * 0.12, 4, "#2a2a2a")

    #backpack, creates backpack
    if backpack:
        rect(t, x - h * 0.22, hip_y + h * 0.05, h * 0.15, h * 0.27, "#3b6ea5", "#22405f", 1)

    #torso, creates the dress
    if dress:
        polygon(t, [(x - h * 0.05, shoulder_y), (x + h * 0.05, shoulder_y),
                    (x + h * 0.16, hip_y - h * 0.08), (x - h * 0.16, hip_y - h * 0.08)],
                shirt, shirt)
    else: #if there's nothing special it creates the shirt
        line(t, (x, hip_y), (x, shoulder_y), shirt, max(5, h * 0.11))

    #arms
    sy = shoulder_y - h * 0.03
    #back arm swings
    a = -swing * 0.8
    line(t, (x, sy), (x + arm_len * math.sin(math.radians(a)),
                      sy - arm_len * math.cos(math.radians(a))), skin, max(2, h * 0.04))
    #front arm
    if suitcase: #prints suitcase
        hx, hy = x + h * 0.14, sy - arm_len * 0.95
        line(t, (x, sy), (hx, hy), skin, max(2, h * 0.04))
        rect(t, hx - h * 0.14, hy - h * 0.26, h * 0.28, h * 0.22, "#7a4a21", "#3d2410", 2)
        line(t, (hx - 5, hy), (hx + 5, hy), "#3d2410", 2)
    elif hold_hand_of is not None:
        hx, hy = hold_hand_of
        line(t, (x, sy), (hx, hy), skin, max(2, h * 0.04))
    else:
        a = swing * 0.8
        line(t, (x, sy), (x + arm_len * math.sin(math.radians(a)),
                          sy - arm_len * math.cos(math.radians(a))), skin, max(2, h * 0.04))

    # head + hair
    circle_at(t, x, shoulder_y + r + 2, r, skin, "#8a5a3a")
    t.penup()
    t.goto(x - r, shoulder_y + r + 4)
    t.setheading(90)
    polygon(t, [(x - r, shoulder_y + r + 3), (x - r * 0.9, shoulder_y + r * 2 + 3),
                (x + r * 0.2, shoulder_y + r * 2.15 + 2), (x + r, shoulder_y + r + 4),
                (x + r * 0.4, shoulder_y + r * 1.5 + 2)], hair, hair)
    if dress:  # long hair
        rect(t, x - r - 1, shoulder_y - 2, 4, r * 1.6, hair)
    # eye (they face right, toward the wall)
    circle_at(t, x + r * 0.4, shoulder_y + r + 3, 1.5, "#222")

    # hand position for hand-holding
    return (x + arm_len * math.sin(math.radians(swing * 0.8)),
            sy - arm_len * math.cos(math.radians(swing * 0.8)))


def draw_family(fx, phase):
    t = actors #im so tired
    t.clear()
    # Positions relative to the front of the family (fx = lead position)
    # Father: front, with suitcase
    draw_person(t, fx, 92, phase, "#3a6f9b", "#2d3a4d", suitcase=True)
    # Mother: next, with dress, holding small child's hand
    kid_x = fx - 62
    kid_h = 52
    kid_hand_y = Peoples_feet + kid_h * 0.80 - kid_h * 0.15
    draw_person(t, fx - 105, 84, phase + 0.5, "#b3475e", "#b3475e", dress=True,
                hold_hand_of=(kid_x + 6, kid_hand_y + 6))
    # Small child between parents
    draw_person(t, kid_x, kid_h, phase + 0.2, "#e6b422", "#4a5d7a", hair="#1d140d")
    # Older kid at the back with a backpack
    draw_person(t, fx - 175, 68, phase + 1.0, "#5aa469", "#3a4a3a", backpack=True,
                hair="#3b2416")


# caption
def caption(text):
    c = turtle.Turtle(visible=False)
    c.penup()
    c.goto(0, 250)
    c.color("#4a2a18")
    c.write(text, align="center", font=("Georgia", 22, "italic"))
    return c


#Contains all main functions
def main():
    draw_scene()
    cap = caption("A family walks the long road...")
    screen.update()

    fx = -420 #where the family starts
    phase = 0.0 #for the swing
    stop_x = 20  # where the family stops, in front of the wall
    try:
        while fx < stop_x:
            fx += 1.8  #adds until family reaches the stop point
            phase += 0.22 #adds until family reaches stop point
            draw_family(fx, phase)
            screen.update()
            time.sleep(0.02)

        # they stop and stand looking at the wall
        draw_family(fx, 0)
        screen.update()
        cap.clear()
        cap.goto(0, 250)
        cap.write("...but a wall stands between them and the other side.",
                  align="center", font=("Georgia", 20, "italic"))
        screen.update()
        time.sleep(3)
        cap.clear()
        cap.write("And they realize, that finding a better life will be hard, but not impossible.",
                  align="center", font=("Georgia", 20, "italic"))
        screen.update()


        # light shimmering through the cracks
        t = 0
        while True:
            t += 1
            actors.clear()
            draw_family(fx, 0)
            # soft glow dots that drift through the cracks
            for crack in CRACKS:
                px, py = crack[len(crack) // 2]
                size = 3 + 2 * math.sin(t / 8 + px)
                circle_at(actors, px + 8 + (t % 40) * 0.6, py, size, "#fff6c0")
            screen.update()
            time.sleep(0.04)
    except (turtle.Terminator, turtle.TurtleGraphicsError):
        pass


if __name__ == "__main__":
    main()
    #yayyyy I FINISHED