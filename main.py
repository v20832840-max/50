def on_pin_pressed_p0():
    global Количествопуль
    Количествопуль = randint(1, 6)
input.on_pin_pressed(TouchPin.P0, on_pin_pressed_p0)

def on_button_pressed_a():
    if пуля == ячейкаиграка:
        basic.show_leds("""
            . . . . .
            . . . . .
            . . # . .
            . . . . .
            . . . . .
            """)
        basic.show_leds("""
            . . . . .
            . # # # .
            . # # # .
            . # # # .
            . . . . .
            """)
        basic.show_leds("""
            # # # # #
            # # # # #
            # # # # #
            # # # # #
            # # # # #
            """)
        basic.show_string("You die!!!!My dear Frends")
    else:
        basic.show_leds("""
            # # # # #
            # # # # .
            # . # . .
            # # . . .
            # # . . .
            """)
        basic.show_string("click")
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_pin_pressed_p1():
    global Количествопуль
    Количествопуль = randint(1, 6)
input.on_pin_pressed(TouchPin.P1, on_pin_pressed_p1)

def on_gesture_shake():
    global ячейкаиграка
    ячейкаиграка = randint(1, 6)
input.on_gesture(Gesture.SHAKE, on_gesture_shake)

Количествопуль = 0
ячейкаиграка = 0
пуля = 0
пуля = randint(1, 6)
ячейкаиграка = 1
basic.show_leds("""
    # # # # #
    # # # # #
    # . # . .
    # # . . .
    # # . . .
    """)

def on_forever():
    pass
basic.forever(on_forever)
