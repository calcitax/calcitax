# Template for the twice-weekly "money tips" Instagram image (1080x1350, cream). Copy, change the title and the 6 tips, run: python3 tools/social/tips_template.py out.png
from PIL import Image, ImageDraw, ImageFont
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; R='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
G=(15,92,77);DG=(10,60,50);GOLD=(240,190,70);CREAM=(250,246,236);DGR=(60,60,60);GR=(110,110,110)
W,H=1080,1350
im=Image.new('RGB',(W,H),CREAM);d=ImageDraw.Draw(im);f=lambda p,s:ImageFont.truetype(p,s)
d.rectangle((0,0,W,20),fill=G);d.rectangle((0,20,W,28),fill=GOLD)
def c(y,s,font,fill):
    w=d.textlength(s,font=font);d.text(((W-w)/2,y),s,font=font,fill=fill);return d.textbbox(((W-w)/2,y),s,font=font)
bb=c(58,'6 MONEY HABITS',f(B,76),G)
bb=c(bb[3]+18,'that build wealth over time',f(R,40),DGR)
d.rounded_rectangle((300,bb[3]+28,780,bb[3]+38),radius=5,fill=GOLD)
items=[('ON SAVING','Pay yourself on payday: set up an','automatic transfer to savings.'),
('ON EMERGENCIES','Aim for 3 to 6 months of expenses','in a separate savings account.'),
('ON SPENDING','Know your needs from your wants.','Track every purchase for a month.'),
('ON CREDIT CARDS','Pay the full balance by the due date.','Minimum payments cost more interest.'),
('ON INVESTING',"Don't put all your eggs in one basket.",'A mix of investments lowers risk.'),
('ON TIME','Start early. Compound interest','means you earn interest on interest.')]
y=bb[3]+52;boxes=[]
for h,l1,l2 in items:
    d.text((90,y),h,font=f(B,38),fill=G);boxes.append(d.textbbox((90,y),h,font=f(B,38)))
    y+=48
    for l in (l1,l2):
        d.text((110,y),l,font=f(R,34),fill=DGR);boxes.append(d.textbbox((110,y),l,font=f(R,34)));y+=42
    y+=14
d.text((90,y),'Source: Financial Consumer Agency of Canada',font=f(R,28),fill=GR);boxes.append(d.textbbox((90,y),'Source: Financial Consumer Agency of Canada',font=f(R,28)))
print('content ends',y+34)
d.rectangle((0,1170,W,H),fill=G);d.rectangle((0,1170,W,1176),fill=GOLD)
c(1192,'Read more at calcitax.com',f(B,44),GOLD);c(1255,'General information, not personal advice  ·  @calcitax',f(R,28),(230,236,240))
for b in boxes: assert b[0]>=90 and b[2]<=990 and b[3]<=1150,b
import sys; im.save(sys.argv[1] if len(sys.argv)>1 else 'tips.png')
