"""Remove English labels from the ITIL figure (Ukrainian labels are overlaid in part4.py)."""
import os
from collections import Counter
from PIL import Image
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'img')
im=Image.open(f'{D}/p31_391.jpg').convert('RGB')
for b in [(130,84,570,138),(129,209,257,265),(286,209,413,265),(444,209,572,265),(129,341,257,395),(286,341,413,395),(444,341,572,395),(56,280,82,410),
          (805,128,945,167),(815,238,935,278),(790,326,955,364),(700,381,1045,410)]:
    reg=im.crop(b); col=Counter(reg.getdata()).most_common(1)[0][0]; im.paste(col,b)
im.save(f'{D}/w_p31_391.jpg',quality=90)
