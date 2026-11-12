from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

f = TTFont("fonts/Bitcount_Ink.ttf")
for a in f["fvar"].axes:
    print(a.axisTag, a.minValue, a.defaultValue, a.maxValue)

position = {a.axisTag: a.defaultValue for a in f["fvar"].axes}
if "wght" in position:
    position["wght"] = 400                      # Strichstärke, nach Geschmack ändern

static = instancer.instantiateVariableFont(f, position)

name = static["name"]
name.names = [n for n in name.names if n.nameID not in (16, 17)]
for n in name.names:
    if n.nameID in (1, 4):
        n.string = "BitcountInkStatic"
    elif n.nameID == 6:
        n.string = "BitcountInkStatic-Regular"
static.save("fonts/BitcountInkStatic.ttf")
print("fertig")