import imageio.v3 as iio
from PIL import Image
import numpy as np

files = ['Bocchi.jpg', 'Bocchi2.jpg']
imagens = []

altura = min(736, 717)
largura = 736
size = (altura, largura)

for f in files:
    img = Image.open(f).convert('RGB').resize(size)
    imagens.append(np.array(img))

iio.imwrite('rock.gif', imagens, duration = 300, loop = 0)
