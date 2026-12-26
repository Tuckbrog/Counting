input.onButtonPressed(Button.A, function () {
    Start = 0
    basic.showString("Hello!")
    basic.showString("How are you today?")
})
input.onButtonPressed(Button.AB, function () {
    Start = 0
    basic.showNumber(1)
    basic.showNumber(2)
    basic.showNumber(3)
    basic.showNumber(4)
    basic.showNumber(5)
    basic.showNumber(6)
    basic.showNumber(7)
    basic.showNumber(8)
    basic.showNumber(9)
})
input.onButtonPressed(Button.B, function () {
    Start = 0
    basic.showLeds(`
        . . . . .
        . # . # .
        . . . . .
        # . . . #
        . # # # .
        `)
})
input.onLogoEvent(TouchButtonEvent.Pressed, function () {
    Start = 0
    basic.clearScreen()
})
let Start = 0
Start = 1
while (Start == 1) {
    basic.showIcon(IconNames.Heart)
    basic.showIcon(IconNames.SmallHeart)
}
