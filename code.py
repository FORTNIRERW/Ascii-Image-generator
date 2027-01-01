
import raylib as rl
from pyray import *
SW = 1280
SH = 720
TITLE = "ascii"
init_window(SW,SH,TITLE)


background_color = BLACK
image = load_image(f"video Images\scene00196.png")



def read_pixels(image:Image,px,py,per):
    starting_px = px
    pixels_list = []
    """reads the pixels in a texture and returns a list full of the pixels there positions and there colors"""
    for _ in range(int(image.height/per)):   
        px = starting_px
        for _ in range(int(image.width/per)):
            pixels_list.append((px,py,get_image_color(image,px,py)))
            px +=per
        py +=per
    return pixels_list
def convert_to_assci(list_pixels:list):
    """takes a list of pixels (px,py,Color(r,g,b,a))"""
    WHITE = 765
    # we need to take the color of each 
    # pixel and add together every value 
    # the closer these values are to zero
    # the less letter they need to have
    word = ""

    
    for pixel in list_pixels:
        current_shade = pixel[2].r+pixel[2].g+pixel[2].b
        if pixel[0] == 0:
            word +="\n"
        if current_shade <30:
            word += "  "
        elif current_shade >=30 and current_shade <100:
            word += ". "
        elif current_shade >=100 and current_shade <200:
            word += "- "
        elif current_shade >=200 and current_shade <300:
            word += ": "
        elif current_shade >=300 and current_shade <400:
            word += "| "
        elif current_shade >=400 and current_shade <500:
            word += "= "
        elif current_shade >=500 and current_shade <600:
            word += "# "
        elif current_shade >=600 and current_shade <700:
            word += "% "
        elif current_shade >=700:
            word += "@ "

    return word
image_drawing = []
while not window_should_close():
    mp = get_mouse_position()
    begin_drawing()
    clear_background(background_color)



    # reads the pixels
    if is_key_pressed(rl.KEY_S):
        image_drawing = read_pixels(image,0,0,12)
        print("done")
    if is_key_pressed(rl.KEY_V):
        with open(f"ascii images\image_ascci.txt","w") as f:
            f.write(convert_to_assci(image_drawing))
        print(f"Succesfully loaded: image")
        close_window()
    end_drawing()