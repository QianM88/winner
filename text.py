from PIL import Image
import numpy as np

pil_image = Image.open('images/ship.bmp')
np_image = np.asarray(pil_image)
print(np_image.shape)
print(np_image)
np_image = np.zeros((2048, 2048, 3), np.uint8)
pil_image = Image.fromarray(np_image)
pil_image.save('black.bmp')

np_image = np.zeros((2048, 2048, 3), np.uint8) + 255
pil_image = Image.fromarray(np_image)
pil_image.save('white.bmp')

np_image = np.zeros((2048, 2048, 3), np.uint8)
np_image[:,:,0] += 255
pil_image = Image.fromarray(np_image)
pil_image.save('red.bmp')

np_image = np.zeros((2048, 2048, 3), np.uint8)
np_image[:,:,0] += 255
np_image[:,:,1] += 255
pil_image = Image.fromarray(np_image)
pil_image.save('yellow.bmp')