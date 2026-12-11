# Vector Graphics
# Copyright (c) 1990-2026 Rob Probin
# Based on original from Rob Probin's Coventry University Project "A Kaunaugh Map Display" 1990-1991.
#
# Released under the MIT License

DISPLI = [
    # These are the display coordinates for the large 1 and large 0
    40, 40, 
    160, 40, 
    80, 40, 
    120, 40, 
    
    40, 160, 
    160, 160, 
    80, 160, 
    120, 160, 
    
    40, 80, 
    160, 80, 
    80, 80, 
    120, 80, 
    
    40, 120, 
    160, 120, 
    80, 120, 
    120, 120, 
]

MOVE = 0
DRAW = 128

GRID = [
    # Basic Grid
    # Outside
    MOVE, 0, 0, DRAW, 40, 40, 
    DRAW, 200, 40, DRAW, 200, 200, DRAW, 40, 200, DRAW, 40, 40, 

    # lines across and down
    MOVE, 80, 40, DRAW, 80, 200, 
    MOVE, 120, 200, DRAW, 120, 40, 
    MOVE, 160, 40,  DRAW, 160, 200, 
    MOVE, 200, 160, DRAW, 40, 160, 
    MOVE, 40, 120,  DRAW, 200, 120, 
    MOVE, 200, 80, DRAW, 40, 80, 
]

GRID_coordinates = [
    # Small 0 and 1's 
    MOVE, 52, 23, DRAW, 58, 23, DRAW, 58, 37, DRAW, 52, 37, DRAW, 52, 23, 
    MOVE, 62, 23, DRAW, 68, 23, DRAW, 68, 37, DRAW, 62, 37, DRAW, 62, 23, 
    MOVE, 92, 23, DRAW, 98, 23, DRAW, 98, 37, DRAW, 92, 37, DRAW, 92, 23, 
    MOVE, 105, 23, DRAW, 105, 37, 
    MOVE, 135, 23, DRAW, 135, 37, 
    MOVE, 145, 23, DRAW, 145, 37, 
    MOVE, 175, 23, DRAW, 175, 37, 
    MOVE, 182, 23, DRAW, 188, 23, DRAW, 188, 37, DRAW, 182, 37, DRAW, 182, 23, 
    MOVE, 21, 53, DRAW, 27, 53, DRAW, 27, 67, DRAW, 21, 67, DRAW, 21, 53, 
    MOVE, 31, 53, DRAW, 37, 53, DRAW, 37, 67, DRAW, 31, 67, DRAW, 31, 53, 
    MOVE, 21, 93, DRAW, 27, 93, DRAW, 27, 107, DRAW, 21, 107, DRAW, 21, 93, 
    MOVE, 34, 93, DRAW, 34, 107, 
    MOVE, 24, 133, DRAW, 24, 147, 
    MOVE, 34, 133, DRAW, 34, 147, 
    MOVE, 24, 173, DRAW, 24, 187, 
    MOVE, 31, 173, DRAW, 37, 173, DRAW, 37, 187, DRAW, 31, 187, DRAW, 31, 173, 

]

Letter_little_A = [
    # Small 'A'
    MOVE, 22, 17, DRAW, 22, 5, DRAW, 24, 3, DRAW, 26, 3, DRAW, 28, 5, DRAW, 28, 10, DRAW, 22, 10, 
    MOVE, 28, 10, DRAW, 28, 17, 
]

Letter_little_B = [
    # Small 'B'
    MOVE, 32, 3, DRAW, 36, 3, DRAW, 38, 5, DRAW, 38, 8, DRAW, 36, 10, DRAW, 32, 10,     
    MOVE, 36, 10, DRAW, 38, 12, DRAW, 38, 15, DRAW, 36, 17, 
    DRAW, 32, 17, DRAW, 32, 3, 
]

Letter_little_C = [
    # Small 'C'
    MOVE, 8, 25, DRAW, 6, 23, DRAW, 4, 23, 
    DRAW, 2, 25, DRAW, 2, 35, DRAW, 4, 37, DRAW, 6, 37, 
    DRAW, 8, 35, 
]

Letter_little_D = [
    # Small 'D'
    MOVE, 12, 23, DRAW, 16, 23, DRAW, 18, 25, 
    DRAW, 18, 35, DRAW, 16, 37, DRAW, 12, 37, DRAW, 12, 23, 
]

LARGE0 = [
    MOVE, 15, 5, DRAW, 25, 5, DRAW, 30, 10, DRAW, 30, 
    30, DRAW, 25, 35, DRAW, 15, 35, DRAW, 10, 30, DRAW, 10, 10, DRAW, 15, 5,  
]


LARGE1 = [
    MOVE, 15, 10, DRAW, 20, 5, DRAW, 20, 35, MOVE, 15, 35, DRAW, 25, 35,  
]

    # Stuff down the bottom of the display
'''
            '''

Letter_K = [
    MOVE, 10, 220, DRAW, 10, 240, MOVE, 20, 240, DRAW, 10, 230, DRAW, 20, 220, 
]

Dash = [
    MOVE, 22, 230, DRAW, 28, 230, 
]

Letter_M = [
    MOVE, 32, 240, DRAW, 32, 220, DRAW, 35, 223, 
    DRAW, 38, 220, DRAW, 38, 240, 
]

Letter_A = [
    MOVE, 42, 240, DRAW, 42, 223, DRAW, 45, 220, 
    DRAW, 48, 223, DRAW, 48, 230, DRAW, 42, 230, 
    MOVE, 48, 230, DRAW, 48, 240,
]

Letter_P = [
    MOVE, 52, 240, DRAW, 52, 220, DRAW, 55, 220, DRAW, 58, 223, DRAW, 58, 227, DRAW, 55, 230, DRAW, 52, 230, 
]

Letter_P2 = [
    MOVE, 62, 240, DRAW, 62, 220, DRAW, 65, 220, DRAW, 68, 223, DRAW, 68, 227, DRAW, 65, 230, DRAW, 62, 230, 
]

Letter_E = [
    MOVE, 78, 240, DRAW, 72, 240, DRAW, 72, 220, 
    DRAW, 78, 220, MOVE, 72, 230, DRAW, 76, 230, 
]

Letter_R = [
    MOVE, 82, 240, DRAW, 82, 220, DRAW, 
    85, 220, DRAW, 88, 223, DRAW, 88, 227, DRAW, 85, 230, DRAW, 88, 233, DRAW, 88, 
    240, 
]

small_b = [    
    MOVE, 100, 225, DRAW, 100, 235, DRAW, 104, 235, DRAW, 104, 230, DRAW, 100, 230, 
]

small_y = [
    MOVE, 106, 230, DRAW, 106, 235, DRAW, 110, 235, DRAW, 110, 240, DRAW, 106, 240, 
    MOVE, 110, 235, DRAW, 110, 230, 
]

Letter_R2 = [ 
    MOVE, 122, 240, DRAW, 122, 220, DRAW, 125, 220, DRAW, 128, 223, 
    DRAW, 128, 227, DRAW, 125, 230, DRAW, 128, 233, DRAW, 128, 240, 
]

Letter_O = [ 
    # O
    MOVE, 135, 240, DRAW, 132, 237, DRAW, 132, 223, DRAW, 135, 220, 
    DRAW, 138, 223, DRAW, 138, 237, DRAW, 135, 240, 

]

Letter_B = [
    # B
    MOVE, 142, 240, 
    DRAW, 142, 220, DRAW, 145, 220, DRAW, 148, 223, DRAW, 148, 227, 
    DRAW, 145, 230, DRAW, 148, 233, DRAW, 148, 237, DRAW, 145, 240, 
    DRAW, 142, 240, 
]

Letter_dot = [ 
    # dot
    MOVE, 154, 240, DRAW, 156, 240, DRAW, 156, 238, 
    DRAW, 154, 238, DRAW, 154, 240, 

]

Letter_P3 = [ 
    # P
    MOVE, 162, 240, DRAW, 162, 220, 
    DRAW, 165, 220, DRAW, 168, 223, DRAW, 168, 227, DRAW, 165, 230, 
    DRAW, 162, 230, 
]

Letter_R3 = [ 
    # R3
    MOVE, 172, 240, DRAW, 172, 220, DRAW, 175, 220, 
    DRAW, 178, 223, DRAW, 178, 227, DRAW, 175, 230, DRAW, 178, 233, 
    DRAW, 178, 240, 

]

Letter_O2 = [ 
    # O2
    MOVE, 185, 240, DRAW, 182, 237, DRAW, 182, 223, 
    DRAW, 185, 220, DRAW, 188, 223, DRAW, 188, 237, DRAW, 185, 240, 

]

Letter_B2 = [ 
    # B
    MOVE, 192, 240, DRAW, 192, 220, DRAW, 195, 220, DRAW, 198, 223, 
    DRAW, 198, 227, DRAW, 195, 230, DRAW, 198, 233, DRAW, 198, 237, 
    DRAW, 195, 240, DRAW, 192, 240, 

]

Letter_I = [ 
    # I
    MOVE, 203, 240, DRAW, 207, 240, 
    MOVE, 205, 240, DRAW, 205, 220, MOVE, 203, 220, DRAW, 207, 220, 

]

Letter_N = [ 
    # N
    MOVE, 212, 240, DRAW, 212, 220, DRAW, 215, 220, DRAW, 218, 223, 
    DRAW, 218, 240, 

]

Letter_cross_dot = [ 
    # Cross dot
    MOVE, 225, 240, DRAW, 230, 240, DRAW, 225, 235, 
    DRAW, 230, 235, DRAW, 225, 240,  
]

all_lines = [
    ( GRID, None, "GRID"),
    ( GRID_coordinates, None, "GRID_coordinates"),
    ( Letter_little_A, None, "Letter_little_A"),
    ( Letter_little_B, None, "Letter_little_B"),
    ( Letter_little_C, None, "Letter_little_C"),
    ( Letter_little_D, None, "Letter_little_D"),
    ( LARGE0, DISPLI, "LARGE0" ),
    ( LARGE1, DISPLI, "LARGE1" ),
    ( Letter_K, None, "Letter_K" ),
    ( Dash, None, "Dash" ),
    ( Letter_M, None, "Letter_M" ),
    ( Letter_A, None, "Letter_A" ),
    ( Letter_P, None, "Letter_P" ),
    ( Letter_P2, None, "Letter_P2" ),
    ( Letter_E, None, "Letter_E" ),
    ( Letter_R, None, "Letter_R" ),
    ( small_b, None, "small_b" ),
    ( small_y, None, "small_y" ),
    ( Letter_R2, None, "Letter_R2" ),
    ( Letter_O, None, "Letter_O" ),
    ( Letter_B, None, "Letter_B" ),
    ( Letter_dot, None, "Letter_dot" ),
    ( Letter_P3, None, "Letter_P3" ),
    ( Letter_R3, None, "Letter_R3" ),
    ( Letter_O2, None, "Letter_O2" ),
    ( Letter_B2, None, "Letter_B2" ),
    ( Letter_I, None, "Letter_I" ),
    ( Letter_N, None, "Letter_N" ),
    ( Letter_cross_dot, None, "Letter_cross_dot" ),
]


def draw_lines(turtle, lines, offset_x = 0, offset_y = 0):
    index = 0
    while index < len(lines):
        state = lines[index]
        index += 1
        x = 2 * (  (lines[index] + offset_x))
        index += 1
        y = 2 * ( - (lines[index] + offset_y))
        index += 1
        if state == DRAW:
            turtle.setposition(x,y)
        elif state == MOVE:
            turtle.teleport(x,y)
        else:
            print("Don't know state?!?! State=", state)

def show_info(name, lines):
    # offset x (minimum)
    # offset y (minimum)
    # height
    # width
    # list of points without offsets, and 128=DRAW, 0=NO_DRAW replaced
    # width, height metadata
    output = []
    index = 0
    number = 0
    min_x = 1000000
    min_y = 1000000
    max_x = 0
    max_y = 0
    while index < len(lines):
        state = lines[index]
        x = lines[index+1]
        y = lines[index+2]
        min_x = min(x, min_x)
        min_y = min(y, min_y)
        max_x = max(x, max_x)
        max_y = max(y, max_y)

        index += 3
        if state == 128:
            state = "DRAW"
        elif state == 0:
            state = "MOVE"
        else:
            print("Don't know state?!?! State=", state)
            continue

        if number == 0:
            output.append("\n    ")
            number = 4
        number -= 1
        output.append(f"{state}, {x}, {y}, ")



    print(f"{name} = ", end="")
    print(f"    {{ offset:({min_x}, {min_y}), data:[ # max=({max_x}, {max_y}), size=({max_x-min_x}, {max_y-min_y})")
    print("[", end="")
    print("".join(output))
    print("] }} \n")

def draw_list(turtle, list_of_lines):
    for item in list_of_lines:
        lines, offset_table, name = item

        if offset_table is None:
            draw_lines(turtle, lines)
            show_info(name, lines)
        else:
            number_entries = len(offset_table)//2
            for i in range(number_entries):
                draw_lines(turtle, lines, offset_x=offset_table[i*2], offset_y=offset_table[2*i+1])



#
# For testing the drawing data above, we use turtle. We could 
# also use tkinter canvas or an add in library.
#

import turtle

def main():
    wn = turtle.Screen()
    wn.bgcolor("light green")
    wn.title("Turtle")
    myTurtle = turtle.Turtle()

    draw_list(myTurtle, all_lines)

    # myTurtle.forward(100)
    turtle.done()
main()
