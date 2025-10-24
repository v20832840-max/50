input.onPinPressed(TouchPin.P0, function () {
    Количествопуль = пуля - 6
    if (true) {
    	
    }
})
input.onButtonPressed(Button.A, function () {
    if (пуля == ячейкаиграка) {
        basic.showLeds(`
            . . . . .
            . . . . .
            . . # . .
            . . . . .
            . . . . .
            `)
        basic.showLeds(`
            . . . . .
            . # # # .
            . # # # .
            . # # # .
            . . . . .
            `)
        basic.showLeds(`
            # # # # #
            # # # # #
            # # # # #
            # # # # #
            # # # # #
            `)
        basic.showString("You die!!!!My dear Frends")
        basic.showLeds(`
            # # # # #
            # # # # .
            # . # . .
            # # . . .
            # # . . .
            `)
    } else {
        basic.showString("click")
    }
})
input.onPinPressed(TouchPin.P1, function () {
    Количествопуль = 0
    if (true) {
    	
    }
})
input.onGesture(Gesture.Shake, function () {
    ячейкаиграка = randint(1, 6)
})
let Количествопуль = 0
let ячейкаиграка = 0
let пуля = 0
пуля = randint(1, 6)
ячейкаиграка = 1
basic.showLeds(`
    # # # # #
    # # # # #
    # . # . .
    # # . . .
    # # . . .
    `)
basic.forever(function () {
	
})
