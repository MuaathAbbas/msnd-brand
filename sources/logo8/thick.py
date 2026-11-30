"""Final-thickness options: same shape, pen width W varied."""
import pen
for w in (115,135,160):
    pen.W=w;pen.GAP=round(22*w/160)
    for dark,v in ((0,'color'),(1,'dark')):
        up,rot=pen.mark('shade',dark,legB=True)
        pen.O.joinpath(f'w{w}-{v}.svg').write_text(up);pen.O.joinpath(f'w{w}-{v}-rot.svg').write_text(rot)
print('ok')
