# Vector Graphics Characters
# Copyright (c) 1990-2026 Rob Probin
# Based on original from Rob Probin's Coventry University Project "A Kaunaugh Map Display" 1990-1991.
#
# Released under the MIT License

MOVE = 0
DRAW = 128

inter_character_gap = 4
inter_line_gap = 5

Dash = {
'size' : (6, 20),
'data' : [
    MOVE, 0, 10, DRAW, 6, 10, 
] } 

Letter_dot20 = {
'size' : (2, 20),
'data' : [
    MOVE, 0, 20, DRAW, 2, 20, DRAW, 2, 18, DRAW, 0, 18, 
    DRAW, 0, 20, 
] } 

Letter_A = {
'size' : (6, 20),
'data' : [
    MOVE, 0, 20, DRAW, 0, 3, DRAW, 3, 0, DRAW, 6, 3, 
    DRAW, 6, 10, DRAW, 0, 10, MOVE, 6, 10, DRAW, 6, 20, 
] } 

Letter_B = {
'size' : (6, 20),
'data' : [
    MOVE, 0, 20, DRAW, 0, 0, DRAW, 3, 0, DRAW, 6, 3, 
    DRAW, 6, 7, DRAW, 3, 10, DRAW, 6, 13, DRAW, 6, 17, 
    DRAW, 3, 20, DRAW, 0, 20, 
] } 

Letter_C = {
'size' : (6, 20),
'data' : [
    MOVE, 6, 4, DRAW, 4, 0, DRAW, 2, 0, DRAW, 0, 4, 
    DRAW, 0, 16, DRAW, 2, 20, DRAW, 4, 20, DRAW, 6, 16, 
] } 

Letter_D = {
'size' : (6, 20),
'data' : [
    MOVE, 0, 0, DRAW, 4, 0, DRAW, 6, 4, DRAW, 6, 16, 
    DRAW, 4, 20, DRAW, 0, 20, DRAW, 0, 0, 
] } 

Letter_E = {
'size' : (6, 20),
'data' : [
    MOVE, 6, 20, DRAW, 0, 20, DRAW, 0, 0, DRAW, 6, 0, 
    MOVE, 0, 10, DRAW, 4, 10, 
] } 

Letter_F = {
'size' : (6, 20),
'data' : [
    MOVE, 0, 20, DRAW, 0, 0, DRAW, 6, 0, 
    MOVE, 0, 10, DRAW, 4, 10, 
] } 

Letter_G = {
'size' : (6, 20),
'data' : [
    MOVE, 6, 4, DRAW, 4, 0, DRAW, 2, 0, DRAW, 0, 4, 
    DRAW, 0, 16, DRAW, 2, 20, DRAW, 6, 20, DRAW, 6, 12, DRAW, 4, 12,
] } 

Letter_H = {
'size' : (6, 20),
'data' : [
    MOVE, 0, 20, DRAW, 0, 0,  
    MOVE, 0, 10, DRAW, 6, 10, 
    MOVE, 6, 0, DRAW, 6, 20, 
] } 

Letter_I = {
'size' : (4, 20),
'data' : [
    MOVE, 0, 20, DRAW, 4, 20, MOVE, 2, 20, DRAW, 2, 0, 
    MOVE, 0, 0, DRAW, 4, 0, 
] } 

Letter_J = {
'size' : (6, 20),
'data' : [
    MOVE, 2, 0, DRAW, 6, 0, 
    DRAW, 6, 16, 
    DRAW, 4, 20, 
    DRAW, 0, 20 
] } 

Letter_K = {
'size' : (6, 20),
'data' : [
    MOVE, 0, 0, DRAW, 0, 20, MOVE, 6, 20, DRAW, 0, 10, 
    DRAW, 6, 0, 
] } 

Letter_L = {
'size' : (6, 20),
'data' : [
    MOVE, 0, 0, DRAW, 0, 20, DRAW, 6, 20
] } 

Letter_M = {
'size' : (6, 20),
'data' : [
    MOVE, 0, 20, DRAW, 0, 0, DRAW, 3, 3, DRAW, 6, 0, 
    DRAW, 6, 20, 
] } 

Letter_N = {
'size' : (6, 20),
'data' : [
    MOVE, 0, 20, DRAW, 0, 0, DRAW, 3, 0, DRAW, 6, 3, 
    DRAW, 6, 20, 
] } 

Letter_O = {
'size' : (6, 20),
'data' : [
    MOVE, 3, 20, DRAW, 0, 17, DRAW, 0, 3, DRAW, 3, 0, 
    DRAW, 6, 3, DRAW, 6, 17, DRAW, 3, 20, 
] } 

Letter_P = {
'size' : (6, 20),
'data' : [
    MOVE, 0, 20, DRAW, 0, 0, DRAW, 3, 0, DRAW, 6, 3, 
    DRAW, 6, 7, DRAW, 3, 10, DRAW, 0, 10, 
] } 

Letter_Q = {
'size' : (6, 20),
'data' : [
    MOVE, 3, 20, DRAW, 0, 17, DRAW, 0, 3, DRAW, 3, 0, 
    DRAW, 6, 3, DRAW, 6, 17, DRAW, 3, 20, 
    MOVE, 6, 20, DRAW, 3, 12,
] } 

Letter_R = {
'size' : (6, 20),
'data' : [
    MOVE, 0, 20, DRAW, 0, 0, DRAW, 3, 0, DRAW, 6, 3, 
    DRAW, 6, 7, DRAW, 3, 10, DRAW, 6, 13, DRAW, 6, 20, 
] } 

Letter_S = {
'size' : (6, 20),
'data' : [
    MOVE, 6, 4, DRAW, 4, 0, DRAW, 2, 0, DRAW, 0, 8, 
    DRAW, 6, 12, DRAW, 4, 20, DRAW, 2, 20, DRAW, 0, 16, 
] } 

Letter_T = {
'size' : (6, 20),
'data' : [
    MOVE, 3, 20, DRAW, 3, 0, 
    MOVE, 0, 0, DRAW, 6, 0, 
] } 

Letter_U = {
'size' : (6, 20),
'data' : [
    MOVE, 0, 0, DRAW, 0, 16, 
    DRAW, 2, 20, DRAW, 4, 20, 
    DRAW, 6, 16, DRAW, 6, 0, 
] } 

Letter_V = {
'size' : (6, 20),
'data' : [
    MOVE, 0, 0, DRAW, 3, 20, DRAW, 6, 0, 
] } 

Letter_W = {
'size' : (6, 20),
'data' : [
    MOVE, 0, 0, DRAW, 0, 20, DRAW, 3, 12, DRAW, 6, 20, 
    DRAW, 6, 0, 
] } 

Letter_X = {
'size' : (6, 20),
'data' : [
    MOVE, 0, 0, DRAW, 6, 20, 
    MOVE, 0, 20, DRAW, 6, 0, 
] } 

Letter_Y = {
'size' : (6, 20),
'data' : [
    MOVE, 0, 0, DRAW, 3, 8, DRAW, 6, 0, 
    MOVE, 3, 8, DRAW, 3, 20, 
] } 

Letter_Z = {
'size' : (6, 20),
'data' : [
    MOVE, 0, 0, DRAW, 6, 0, 
    DRAW, 0, 20, DRAW, 6, 20, 
] } 


Number_0 = {
'size' : (6, 20),
'data' : [
    MOVE, 0, 0, DRAW, 6, 0, DRAW, 6, 20, 
    DRAW, 0, 20, DRAW, 0, 0, 
] } 

Number_1 = {
'size' : (4, 20),
'data' : [
    MOVE, 2, 20, DRAW, 2, 0, 
] } 


Number_2 = {
'size' : (6, 20),
'data' : [
    MOVE, 0, 0, DRAW, 6, 0, DRAW, 6, 10, DRAW, 0, 10, 
    DRAW, 0, 20, DRAW, 6, 20, 
] } 

Number_3 = {
'size' : (6, 20),
'data' : [
    MOVE, 0, 20, DRAW, 6, 20, DRAW, 6, 0, DRAW, 0, 0, 
    MOVE, 2, 10, DRAW, 6, 10, 
] } 

Number_4 = {
'size' : (6, 20),
'data' : [
    MOVE, 0, 0, DRAW, 0, 12, DRAW, 6, 12, 
    MOVE, 3, 20, DRAW, 3, 8, 
] } 

Number_5 = {
'size' : (6, 20),
'data' : [
    MOVE, 6, 0, DRAW, 0, 0, DRAW, 0, 10, DRAW, 6, 10,  
    DRAW, 6, 20, DRAW, 0, 20, 
] } 

Number_6 = {
'size' : (6, 20),
'data' : [
    MOVE, 6, 0, DRAW, 0, 0, DRAW, 0, 10, DRAW, 6, 10, 
    DRAW, 6, 20, DRAW, 0, 20, DRAW, 0, 10,
] } 

Number_7 = {
'size' : (6, 20),
'data' : [
    MOVE, 0, 0, DRAW, 6, 0, DRAW, 6, 20
] } 

Number_8 = {
'size' : (6, 20),
'data' : [
    MOVE, 0, 0, DRAW, 6, 0, DRAW, 6, 20, DRAW, 0, 20, DRAW, 0, 0,
    MOVE, 0, 10, DRAW,  6, 10,
] } 

Number_9 = {
'size' : (6, 20),
'data' : [
    MOVE, 0, 20, DRAW, 6, 20, DRAW, 6, 0, DRAW, 0, 0, 
    DRAW, 0, 10, DRAW, 6, 10, 
] } 

Letter_space = {
'size' : (6, 20),
'data' : [
] } 

alphabet = [
    ( Letter_A, None, "A", (0, 0) ),
    ( Letter_B, None, "B", None ),
    ( Letter_C, None, "C", None ),
    ( Letter_D, None, "D", None ),
    ( Letter_E, None, "E", None ),
    ( Letter_F, None, "F", None ),
    ( Letter_G, None, "G", None ),
    ( Letter_H, None, "H", None ),
    ( Letter_I, None, "I", None ),
    ( Letter_J, None, "J", None ),
    ( Letter_K, None, "K", None ),
    ( Letter_L, None, "L", None ),
    ( Letter_M, None, "M", None ),
    ( Letter_N, None, "N", None ),
    ( Letter_O, None, "O", None ),
    ( Letter_P, None, "P", None ),
    ( Letter_Q, None, "Q", None ),
    ( Letter_R, None, "R", None ),
    ( Letter_S, None, "S", None ),
    ( Letter_T, None, "T", None ),
    ( Letter_U, None, "U", None ),
    ( Letter_V, None, "V", None ),
    ( Letter_W, None, "W", None ),
    ( Letter_X, None, "X", None ),
    ( Letter_Y, None, "Y", None ),
    ( Letter_Z, None, "Z", None ),
    ( Number_0, None, "0", None ),
    ( Number_1, None, "1", None ),
    ( Number_2, None, "2", None ),
    ( Number_3, None, "3", None ),
    ( Number_4, None, "4", None ),
    ( Number_5, None, "5", None ),
    ( Number_6, None, "6", None ),
    ( Number_7, None, "7", None ),
    ( Number_8, None, "8", None ),
    ( Number_9, None, "9", None ),

    ( Dash, None, "-", None ),
    ( Letter_dot20, None, ".", None ),
    ( Letter_space, None, " ", None ),
]

letter_lookup = {}
for element in alphabet:
    lines, offset_table, name, offset = element
    letter_lookup[name] = lines


#
# Specials used by kmap display
#


GRID = {
'size' : (200, 200),
'data' : [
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
] }

# Small 0 and 1's 
GRID_coordinates = {
'size' : (167, 164),
'data' : [
    MOVE, 31, 0, DRAW, 37, 0, DRAW, 37, 14, DRAW, 31, 14, DRAW, 31, 0, 
    MOVE, 41, 0, DRAW, 47, 0, DRAW, 47, 14, DRAW, 41, 14, DRAW, 41, 0, 
    MOVE, 71, 0, DRAW, 77, 0, DRAW, 77, 14, DRAW, 71, 14, DRAW, 71, 0, 
    MOVE, 84, 0, DRAW, 84, 14, 
    MOVE, 114, 0, DRAW, 114, 14, MOVE, 124, 0, DRAW, 124, 14, 
    MOVE, 154, 0, DRAW, 154, 14, 
    MOVE, 161, 0, DRAW, 167, 0, DRAW, 167, 14, DRAW, 161, 14, DRAW, 161, 0, 
    MOVE, 0, 30, DRAW, 6, 30, DRAW, 6, 44, DRAW, 0, 44, DRAW, 0, 30, 
    MOVE, 10, 30, DRAW, 16, 30, DRAW, 16, 44, DRAW, 10, 44, DRAW, 10, 30, 
    MOVE, 0, 70, DRAW, 6, 70, DRAW, 6, 84, DRAW, 0, 84, DRAW, 0, 70, 
    MOVE, 13, 70, DRAW, 13, 84, 
    MOVE, 3, 110, DRAW, 3, 124, 
    MOVE, 13, 110, DRAW, 13, 124, 
    MOVE, 3, 150, DRAW, 3, 164, 
    MOVE, 10, 150, DRAW, 16, 150, DRAW, 16, 164, DRAW, 10, 164, DRAW, 10, 150, 
] } 

Letter_little_A = {
'size' : (6, 14),
'data' : [
    MOVE, 0, 14, DRAW, 0, 2, DRAW, 2, 0, DRAW, 4, 0, 
    DRAW, 6, 2, DRAW, 6, 7, DRAW, 0, 7, MOVE, 6, 7, 
    DRAW, 6, 14, 
] } 

Letter_little_B = {
'size' : (6, 14),
'data' : [
    MOVE, 0, 0, DRAW, 4, 0, DRAW, 6, 2, DRAW, 6, 5, 
    DRAW, 4, 7, DRAW, 0, 7, MOVE, 4, 7, DRAW, 6, 9, 
    DRAW, 6, 12, DRAW, 4, 14, DRAW, 0, 14, DRAW, 0, 0, 
] } 

Letter_little_C = {
'size' : (6, 14),
'data' : [
    MOVE, 6, 2, DRAW, 4, 0, DRAW, 2, 0, DRAW, 0, 2, 
    DRAW, 0, 12, DRAW, 2, 14, DRAW, 4, 14, DRAW, 6, 12, 
] } 

Letter_little_D = {
'size' : (6, 14),
'data' : [
    MOVE, 0, 0, DRAW, 4, 0, DRAW, 6, 2, DRAW, 6, 12, 
    DRAW, 4, 14, DRAW, 0, 14, DRAW, 0, 0, 
] } 


LARGE0 = {
'size' : (20, 30),
'data' : [
    MOVE, 5, 0, DRAW, 15, 0, DRAW, 20, 5, DRAW, 20, 25, 
    DRAW, 15, 30, DRAW, 5, 30, DRAW, 0, 25, DRAW, 0, 5, 
    DRAW, 5, 0, 
] } 


LARGE1 = {
'size' : (10, 30),
'data' : [
    MOVE, 0, 5, DRAW, 5, 0, DRAW, 5, 30, MOVE, 0, 30, 
    DRAW, 10, 30, 
] } 

small_b = {
'size' : (4, 10),
'data' : [
    MOVE, 0, 0, DRAW, 0, 10, DRAW, 4, 10, DRAW, 4, 5, 
    DRAW, 0, 5, 
] } 

small_y = {
'size' : (4, 10),
'data' : [
    MOVE, 0, 0, DRAW, 0, 5, DRAW, 4, 5, DRAW, 4, 10, 
    DRAW, 0, 10, MOVE, 4, 5, DRAW, 4, 0, 
] } 


Letter_wide_K = {
'size' : (10, 20),
'data' : [
    MOVE, 0, 0, DRAW, 0, 20, MOVE, 10, 20, DRAW, 0, 10, 
    DRAW, 10, 0, 
] } 

Letter_cross_dot = {
'size' : (5, 5),
'data' : [
    MOVE, 0, 5, DRAW, 5, 5, DRAW, 0, 0, DRAW, 5, 0, 
    DRAW, 0, 5, 
] } 

Letter_dot_no_offset = {
'size' : (2, 2),
'data' : [
    MOVE, 0, 2, DRAW, 2, 2, DRAW, 2, 0, DRAW, 0, 0, 
    DRAW, 0, 2, 
] } 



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


origin_kmap = [
    ( GRID, None, "GRID", (0, 0)),
    ( GRID_coordinates, None, "GRID_coordinates", (21, 23)),
    ( Letter_little_A, None, "Letter_little_A", (22, 3)),
    ( Letter_little_B, None, "Letter_little_B", (32, 3)),
    ( Letter_little_C, None, "Letter_little_C", (2, 23)),
    ( Letter_little_D, None, "Letter_little_D", (12, 23)),
    ( LARGE0, DISPLI, "LARGE0", (10, 5) ),
    ( LARGE1, DISPLI, "LARGE1", (15, 5) ),
    ( Letter_wide_K, None, "Letter_wide_K", (10, 220) ),
    ( Dash, None, "Dash", (22, 220) ),
    ( Letter_M, None, "Letter_M", (32, 220) ),
    ( Letter_A, None, "Letter_A", (42, 220) ),
    ( Letter_P, None, "Letter_P", (52, 220) ),
    ( Letter_P, None, "Letter_P2", (62, 220) ),
    ( Letter_E, None, "Letter_E", (72, 220) ),
    ( Letter_R, None, "Letter_R", (82, 220) ),
    ( small_b, None, "small_b", (100, 225) ),
    ( small_y, None, "small_y", (106, 230) ),
    ( Letter_R, None, "Letter_R2", (122, 220) ),
    ( Letter_O, None, "Letter_O", (132, 220) ),
    ( Letter_B, None, "Letter_B", (142, 220) ),
    ( Letter_dot_no_offset, None, "Letter_dot_no_offset", (154, 238) ),
    ( Letter_P, None, "Letter_P3", (162, 220) ),
    ( Letter_R, None, "Letter_R3", (172, 220) ),
    ( Letter_O, None, "Letter_O2", (182, 220) ),
    ( Letter_B, None, "Letter_B2", (192, 220) ),
    ( Letter_I, None, "Letter_I", (203, 220) ),
    ( Letter_N, None, "Letter_N", (212, 220) ),
    ( Letter_cross_dot, None, "Letter_cross_dot", (225, 235) ),
]


def draw_lines(turtle, shape, offset_x = 0, offset_y = 0):

    size = shape['size']
    lines = shape['data']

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

    return size

def show_info(name, shape):
    # offset x (minimum)
    # offset y (minimum)
    # height
    # width

    size = shape['size']
    size_x = size[0]
    size_y = size[1] 

    lines = shape['data']

    # Find min and max
    index = 0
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

    if size_x != (max_x - min_x) or size_y != (max_y - min_y):
        print("Size doesn't match?")
        print(f"    {size_x} != ({max_x} - {min_x}) or {size_y} != ({max_y} - {min_y})")
              
    # list of points without offsets, and 128=DRAW, 0=NO_DRAW replaced
    # width, height metadata

    output = []
    index = 0
    number = 0
    while index < len(lines):
        state = lines[index]
        x = lines[index+1]
        y = lines[index+2]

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
        output.append(f"{state}, {x-min_x}, {y-min_y}, ")

    #print(f"{name} = {{")
    #print(f"'size' : ({max_x-min_x}, {max_y-min_y}),")
    #print("'data' : [", end="")
    #print("".join(output))
    #print("] } \n")
    #print(f"# offset   , ({min_x}, {min_y})")
    #print()

def draw_list(turtle, list_of_lines):
    last_offset_x = 0
    last_offset_y = 0

    for item in list_of_lines:
        lines, offset_table, name, offset = item
        if offset != None:
            base_offset_x = offset[0]
            base_offset_y = offset[1]
        else:
            base_offset_x = last_offset_x + 14
            base_offset_y =last_offset_y
            if base_offset_x > 200:
                base_offset_x = 0
                base_offset_y += 25

        last_offset_x = base_offset_x
        last_offset_y = base_offset_y

        if offset_table is None:
            draw_lines(turtle, lines, offset_x = base_offset_x, offset_y = base_offset_y)
            show_info(name, lines)
        else:
            number_entries = len(offset_table)//2
            for i in range(number_entries):
                draw_lines(turtle, lines, offset_x = base_offset_x + offset_table[i*2], offset_y = base_offset_y + offset_table[2*i+1])
                show_info(name, lines)

def draw_string(turtle, current_offset_x, current_offset_y, string):
    for char in string:
        if char in letter_lookup:
            lines = letter_lookup[char]
        else:
            lines = letter_lookup["X"]

        size = draw_lines(turtle, lines, offset_x = current_offset_x, offset_y = current_offset_y)
        size_x = size[0]
        size_y = size[1]
        current_offset_x += size_x + inter_character_gap
        if current_offset_x > 200:
            current_offset_x = 0
            current_offset_y += size_y + inter_line_gap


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

    #draw_list(myTurtle, origin_kmap)

    draw_list(myTurtle, alphabet)
    draw_string(myTurtle, 0, 100, "HELLO - THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG.")

    # myTurtle.forward(100)
    turtle.done()
main()
