"""The monitor ROM: the zero page and RAM it uses, its routines, and the keys GETKEY returns.
The display shows the address in MONITOR_DISPLAY_ADDRESS_LO and _HI, then MONITOR_DISPLAY_DATA, as SCANDS does."""

MONITOR_PC_LO              = 0xef   # the registers the monitor saves, and GO restores
MONITOR_PC_HI              = 0xf0
MONITOR_STATUS             = 0xf1
MONITOR_STACK_POINTER      = 0xf2
MONITOR_A                  = 0xf3
MONITOR_Y                  = 0xf4
MONITOR_X                  = 0xf5
MONITOR_DISPLAY_DATA       = 0xf9   # the right two digits
MONITOR_DISPLAY_ADDRESS_LO = 0xfa   # the middle two digits
MONITOR_DISPLAY_ADDRESS_HI = 0xfb   # the left two digits

MONITOR_TTY_BIT_TIME_LO    = 0x17f2 # the teletype's speed, which a reset measures from the first key typed on it:
MONITOR_TTY_BIT_TIME_HI    = 0x17f3 #  set it to print without that, e.g. $001a for 2400 baud
MONITOR_TAPE_START_LO      = 0x17f5 # the first address saved to tape
MONITOR_TAPE_START_HI      = 0x17f6
MONITOR_TAPE_END_LO        = 0x17f7 # the address after the last one saved
MONITOR_TAPE_END_HI        = 0x17f8
MONITOR_TAPE_ID            = 0x17f9 # $01-$fe, or $00 to load any, $ff to load at MONITOR_TAPE_START_LO and _HI
MONITOR_NMI_VECTOR         = 0x17fa # the ST key gives an NMI, so this is usually MONITOR_ROM_SAVE
MONITOR_NMI_VECTOR_LO      = 0x17fa
MONITOR_NMI_VECTOR_HI      = 0x17fb
MONITOR_IRQ_VECTOR         = 0x17fe # and brk, so this is usually MONITOR_ROM_SAVE too
MONITOR_IRQ_VECTOR_LO      = 0x17fe
MONITOR_IRQ_VECTOR_HI      = 0x17ff

MONITOR_ROM_DUMPT          = 0x1800 # save to tape, from MONITOR_TAPE_START_LO and _HI up to MONITOR_TAPE_END_LO and _HI, as MONITOR_TAPE_ID
MONITOR_ROM_LOADT          = 0x1873 # load from tape, the program with MONITOR_TAPE_ID
MONITOR_ROM_ONE            = 0x199e # send a 3700 Hz tone to tape
MONITOR_ROM_ZRO            = 0x19c4 # send a 2400 Hz tone to tape
MONITOR_ROM_PLLCAL         = 0x1a6b # send the PLL reference tone to tape
MONITOR_ROM_SAVE           = 0x1c00 # save the registers and enter the monitor, the address to put in MONITOR_NMI_VECTOR or MONITOR_IRQ_VECTOR
MONITOR_ROM_RST            = 0x1c22 # reset
MONITOR_ROM_DETCPS         = 0x1c2a # measure the teletype's speed
MONITOR_ROM_START          = 0x1c4f # enter the monitor
MONITOR_ROM_PRTPNT         = 0x1e1e # teletype: print MONITOR_DISPLAY_ADDRESS_LO and _HI
MONITOR_ROM_CRLF           = 0x1e2f # teletype: print a carriage return and line feed
MONITOR_ROM_PRTBYT         = 0x1e3b # teletype: print a as two hex digits
MONITOR_ROM_GETCH          = 0x1e5a # teletype: read a character into a
MONITOR_ROM_OUTSP          = 0x1e9e # teletype: print a space
MONITOR_ROM_OUTCH          = 0x1ea0 # teletype: print the character in a, at MONITOR_TTY_BIT_TIME_LO and _HI
MONITOR_ROM_AK             = 0x1efe # keypad: a is 0 when no key is pressed
MONITOR_ROM_SCAND          = 0x1f19 # display MONITOR_DISPLAY_ADDRESS_LO and _HI, and the byte there
MONITOR_ROM_SCANDS         = 0x1f1f # display MONITOR_DISPLAY_ADDRESS_LO, _HI and MONITOR_DISPLAY_DATA, once
MONITOR_ROM_KEYIN          = 0x1f40 # keypad: set it up for GETKEY
MONITOR_ROM_INCPT          = 0x1f63 # add 1 to MONITOR_DISPLAY_ADDRESS_LO and _HI
MONITOR_ROM_GETKEY         = 0x1f6a # keypad: the key pressed, into a, see MONITOR_KEY_
MONITOR_ROM_GETBYT         = 0x1f9d # teletype: read two hex digits into a
MONITOR_ROM_TABLE          = 0x1fe7 # the LED segments of the hex digits 0-f

MONITOR_KEY_AD             = 0x10   # GETKEY: 0-15 for the hex keys, then these
MONITOR_KEY_DA             = 0x11
MONITOR_KEY_PLUS           = 0x12
MONITOR_KEY_GO             = 0x13
MONITOR_KEY_PC             = 0x14
MONITOR_KEY_NONE           = 0x15
