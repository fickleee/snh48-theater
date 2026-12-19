"""Street and aerial estimates; exposed tips, not structural grid centres."""
# A 2023 aerial places the top of the west return about 14 m behind the
# first step at the front; the lip is also visible above the July 2026 hoarding.
START=7.125
END=21.52
OUTSIDE=-9.085
INSIDE=-5.369
HIGH=15.523
LOW=12.081
# Bottom outside end of the folded flashing. Kept in sync with roof.py.
LIP=(OUTSIDE-.092, END, HIGH-.236)
OLD=(-9.374, START, HIGH)

