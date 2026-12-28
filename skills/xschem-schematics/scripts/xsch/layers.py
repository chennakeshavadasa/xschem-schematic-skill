"""The layers of xschem and what a sheet uses each of them for. The colours are xschem's own (dark window); nothing is recoloured, so a picture looks like the window."""
BG, WIRE, GRID, TEXT, DEV = 0, 1, 2, 3, 4                         # background, wires, thin grid lines, text, symbols and frames
SIZE, OP, CUR = 13, 15, 21                                        # W / L and other sizes; voltages, gm/ID, resistances; currents
DOES, SPEC, REV, LAY, GREY = 8, 9, 10, 11, 14                     # the boxes: what it does, specification, review, layout; limits and side remarks
S1, S2, S3, S4, PALE = 1, 21, 10, 16, 2                           # curves in clearly different hues; a shade behind something
MATCH = (8, 18, 17, 20, 16, 9)                                    # groups of devices that must match: A, B, C ... each in a colour of its own
GOOD, BAD = 11, 7                                                 # a value inside its limit, a value beyond it
