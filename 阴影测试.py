# -*- coding: utf-8 -*-
import time
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter


def shadow_test(input_path, radius=12, offset=10, shadow_color=(0, 0, 0, 140)):
    width, height = 400, 300
    border = 50
    canvas_size = (width+2*border, height+2*border)
    canvas = Image.new("RGBA", canvas_size, color=(0, 0, 0, 0))
    shadow_size = (width, height)
    shadow = Image.new("RGBA", shadow_size, (0, 0, 0, 100))
    shadow.show()
    canvas.paste(shadow, (border,border), shadow)
    canvas = canvas.filter(ImageFilter.GaussianBlur(radius=20))
    canvas.show()







def makeShadow(image, iterations, border, offset, backgroundColour, shadowColour):
    # image: base image to give a drop shadow
    # iterations: number of times to apply the blur filter to the shadow
    # border: border to give the image to leave space for the shadow
    # offset: offset of the shadow as [x,y]
    # backgroundCOlour: colour of the background
    # shadowColour: colour of the drop shadow

    image = Image.open(image)
    image.convert("RGBA")

    # Calculate the size of the shadow's image
    fullWidth = image.size[0] + abs(offset[0]) + 2 * border
    fullHeight = image.size[1] + abs(offset[1]) + 2 * border

    # Create the shadow's image. Match the parent image's mode.
    shadow = Image.new("RGBA", (fullWidth, fullHeight), backgroundColour)

    # Place the shadow, with the required offset
    shadowLeft = border + max(offset[0], 0)  # if <0, push the rest of the image right
    shadowTop = border + max(offset[1], 0)  # if <0, push the rest of the image down
    # Paste in the constant colour
    shadow.paste(shadowColour,
                 [shadowLeft, shadowTop,
                  shadowLeft + image.size[0],
                  shadowTop + image.size[1]])

    # Apply the BLUR filter repeatedly
    for i in range(iterations):
        shadow = shadow.filter(ImageFilter.BLUR)
    # shadow = shadow.filter(ImageFilter.BoxBlur(radius=50))

    # Paste the original image on top of the shadow
    imgLeft = border - min(offset[0], 0)  # if the shadow offset was <0, push right
    imgTop = border - min(offset[1], 0)  # if the shadow offset was <0, push down
    shadow.paste(image, (imgLeft, imgTop))
    shadow.show()
    # return shadow

def create_shadow(image_path, offset=(15, 15), color=(0, 0, 0,128), radius=5):
    # 加载图像并创建带阴影的空白背景
    image = Image.open(image_path).convert('RGBA')
    img_with_shadow = Image.new('RGBA', (image.width + offset[0], image.height + offset[1]), (255, 255, 255, 0))
    # 计算阴影的位置
    shadow = Image.new('RGBA', (image.width + offset[0] * 2, image.height + offset[1] * 2), color)
    draw = ImageDraw.Draw(shadow)
    draw.ellipse((0, 0, radius * 2, radius * 2), fill=color)
    shadow = shadow.filter(ImageFilter.GaussianBlur(50))
    # 将模糊的阴影放入新图像
    img_with_shadow.paste(shadow, (offset[0], offset[1]))
    # 将原始图像放上阴影图像
    img_with_shadow.paste(image, (0, 0), image)
    img_with_shadow.show()
    # return img_with_shadow # 使用函数创建带阴影的图像
    # shadow_image = create_shadow("example.jpg", offset=(15, 15), color=(0, 0, 0, 128), radius=5)
    # shadow_image.show()

if __name__ == '__main__':
    # makeShadow("C:\\Users\Immortal Jreey\Pictures\壁纸\【哲风壁纸】天际线-宁静-安逸.png",
    #            iterations=20,
    #            border=50,
    #            offset=(0,0),
    #            backgroundColour=(255, 255, 255, 255),
    #            shadowColour=(0, 0, 0, 140))

    # create_shadow("C:\\Users\Immortal Jreey\Pictures\壁纸\【哲风壁纸】天际线-宁静-安逸.png")
    shadow_test(None)
