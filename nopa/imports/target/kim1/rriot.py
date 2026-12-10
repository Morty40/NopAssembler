"""The registers of the two 6530 RRIOTs, each with ROM, RAM, two I/O ports and a timer.
The 6530-003 is free for programs, the 6530-002 runs the display, the keypad, the teletype and the tape.

A timer counts down from the value written to it, once every 1, 8, 64 or 1024 cycles, by the register
written to, and goes on counting every cycle after it passes 0."""

RRIOT003_DATA_PORTA                 = 0x1700 # on the application connector
RRIOT003_DATA_DIRECTION_PORTA       = 0x1701
RRIOT003_DATA_PORTB                 = 0x1702 # on the application connector, without bit 6. Bit 7 can be the timer interrupt, wired to IRQ or NMI
RRIOT003_DATA_DIRECTION_PORTB       = 0x1703
RRIOT003_TIMER_DIVIDE1              = 0x1704 # write: start the timer, without its interrupt
RRIOT003_TIMER_DIVIDE8              = 0x1705
RRIOT003_TIMER_DIVIDE64             = 0x1706
RRIOT003_TIMER_COUNT                = 0x1706 # read: the count, and turn off the interrupt
RRIOT003_TIMER_DIVIDE1024           = 0x1707
RRIOT003_TIMER_STATUS               = 0x1707 # read: bit 7 is set once the count passes 0
RRIOT003_TIMER_DIVIDE1_INTERRUPT    = 0x170c # write: start the timer, with its interrupt
RRIOT003_TIMER_DIVIDE8_INTERRUPT    = 0x170d
RRIOT003_TIMER_DIVIDE64_INTERRUPT   = 0x170e
RRIOT003_TIMER_COUNT_INTERRUPT      = 0x170e # read: the count, and turn on the interrupt
RRIOT003_TIMER_DIVIDE1024_INTERRUPT = 0x170f

RRIOT002_DATA_PORTA                 = 0x1740 # bits 0-6: the LED segments and the keypad, bit 7: teletype in
RRIOT002_DATA_DIRECTION_PORTA       = 0x1741
RRIOT002_DATA_PORTB                 = 0x1742 # bit 0: teletype out, bits 1-4: the digit or key row, through a 74145, bit 7: tape in and out
RRIOT002_DATA_DIRECTION_PORTB       = 0x1743
RRIOT002_TIMER_DIVIDE1              = 0x1744 # the monitor's timer, for the tape and the teletype
RRIOT002_TIMER_DIVIDE8              = 0x1745
RRIOT002_TIMER_DIVIDE64             = 0x1746
RRIOT002_TIMER_COUNT                = 0x1746
RRIOT002_TIMER_DIVIDE1024           = 0x1747
RRIOT002_TIMER_STATUS               = 0x1747
RRIOT002_TIMER_DIVIDE1_INTERRUPT    = 0x174c
RRIOT002_TIMER_DIVIDE8_INTERRUPT    = 0x174d
RRIOT002_TIMER_DIVIDE64_INTERRUPT   = 0x174e
RRIOT002_TIMER_COUNT_INTERRUPT      = 0x174e
RRIOT002_TIMER_DIVIDE1024_INTERRUPT = 0x174f
