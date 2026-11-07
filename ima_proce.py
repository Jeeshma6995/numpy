import numpy as np
from PIL import Image
def grayscale():
  gray=(
    0.299*arr[ : , :, 0]+
    0.587*arr[ : , :, 1]+
    0.114*arr[ : , :, 2]
  )
  Image.fromarray(gray.astype(np.uint8)).save("gray.jpg")
def brightnessincrease():
    #np.clip(arr,x,y) is used to clip the array values between (x,y) range 
    increase=np.clip(arr.astype(np.int16)+90,0,255)
    Image.fromarray(increase.astype(np.uint8)).save("increase.jpg")
def imagenegative():
    imageneg=np.clip(255-arr,0,255)
    Image.fromarray(imageneg.astype(np.uint8)).save("imagenegative.jpg")
def lowerbrightness():
   decrease=np.clip(arr.astype(np.int16)-90,0,255)
   Image.fromarray(decrease.astype(np.uint8)).save("decrease.jpg")
def ContrastAdjustment():
   #darker ones become darker(negative) while bright ones becomes brighter(positive).128 pixel becomes 0 
   con=np.clip((arr.astype(np.float32)-128)*1.5+128,0,255)
   Image.fromarray(con.astype(np.uint8)).save("con.jpg")
   #basically means create a image from the array of this type and save it as this
img=Image.open("photo.jpeg").convert("RGB")
arr=np.array(img)
brightnessincrease()
#main difference between clipping and astype is that clippping changes values,
#like outof range values to range edges that is permettied while astype just makes them be that range
# ....just to show no value change