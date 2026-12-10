"""The KIM-1's memory: 1K of RAM at $0000, with zero page and the stack, then the RRIOTs' RAM and I/O at $1700, and the monitor ROM at $1800.
Only address lines A10-A12 are decoded, so the first 8K repeat every 8K, and the ROM's vectors at $1ffa are also at $fffa."""

PROGRAM_START = 0x0200 # where programs usually start, after zero page and the stack, up to $03ff
