def on_button_pressed_a():
    global Start
    Start = 0
    basic.show_string("Hello!")
    basic.show_string("How are you today?")
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_ab():
    global Start
    Start = 0
    basic.show_number(1)
    basic.show_number(2)
    basic.show_number(3)
    basic.show_number(4)
    basic.show_number(5)
    basic.show_number(6)
    basic.show_number(7)
    basic.show_number(8)
    basic.show_number(9)
input.on_button_pressed(Button.AB, on_button_pressed_ab)

def on_button_pressed_b():
    global Start
    Start = 0
    basic.show_leds("""
        . . . . .
        . # . # .
        . . . . .
        # . . . #
        . # # # .
        """)
input.on_button_pressed(Button.B, on_button_pressed_b)

def on_logo_pressed():
    global Start
    Start = 0
    basic.clear_screen()
input.on_logo_event(TouchButtonEvent.PRESSED, on_logo_pressed)

Start = 0
Start = 1
while Start == 1:
    basic.show_icon(IconNames.HEART)
    basic.show_icon(IconNames.SMALL_HEART)