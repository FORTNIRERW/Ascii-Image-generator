import os
from PIL import ImageDraw, Image, ImageFont


font_c = "consola.ttf"
font = ImageFont.truetype(font_c,10)

#for every file within the folder that im currently in
for filename in os.listdir("C:/Users/Roman/Documents/PythonProjects/Ascii Image generator/ascii images"):
    if filename.endswith(".txt"):
        print(filename)
        with open(f"ascii images/{filename}","r",encoding="utf-8") as f:
            text = f.read()
        picture = Image.new("RGB",[2000,2000],(0,0,0))
        draw = ImageDraw.Draw(picture)

        draw.text((0,0),text,(255,255,255),spacing=1,align="center",font=font)
        picture.save(str("ascii_text_to_images/"+filename.replace(".txt",".png")))
        print(filename+ " has been converted succesfully")