import time
from pathlib import Path


from PIL import Image, ImageDraw, ImageFilter,ImageFont


def add_rounded_shadow(
    image: Image.Image,
    radius=50,
    offset=(12, 12),
    shadow_color=(0, 0, 0, 0),
    blur_radius=20,
    border=20,
    background_color=(0, 0, 0, 0),
):
    """
    给图片添加圆角 + 圆角阴影
    """

    if image.mode != "RGBA":
        image = image.convert("RGBA")

    width, height = image.size

    # ---------- 1. 创建圆角 mask ----------
    mask = Image.new("L", (width, height), 0)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle(
        (0, 0, width, height),
        radius=radius,
        fill=255
    )

    # ---------- 2. 应用圆角到原图 ----------
    rounded_image = Image.new("RGBA", (width, height))
    rounded_image.paste(image, (0, 0), mask)

    # ---------- 3. 创建阴影层 ----------
    shadow = Image.new("RGBA", (width, height), shadow_color)
    shadow.putalpha(mask)


    # ---------- 4. 新画布 ----------
    total_width = width + abs(offset[0]) + 2 * border
    total_height = height + abs(offset[1]) + 2 * border
    print(total_width,total_height,width,height)
    canvas = Image.new("RGBA", (total_width, total_height), background_color)

    # ---------- 5. 粘贴并模糊阴影 ----------
    shadow_pos = (
        border + max(offset[0], 0),
        border + max(offset[1], 0),
    )
    print(shadow_pos)
    canvas.paste(shadow, shadow_pos, shadow)
    canvas = canvas.filter(ImageFilter.GaussianBlur(blur_radius))
    # canvas.show()

    # ---------- 6. 粘贴圆角图片 ----------
    image_pos = (
        border - min(offset[0], 0),
        border - min(offset[1], 0),
    )
    canvas.paste(rounded_image, image_pos, rounded_image)

    return canvas, mask


def gaussian_blur_center_overlay_imager(input_path, output_path, blur_radius=10, scale=0.8):

    def add_rounded_corners(image, radius):
        try:
            # 打开输入图片
            img = image.convert("RGBA")  # 确保图片为 RGBA 模式以支持透明度
            width, height = img.size

            # 创建一个与原图相同大小的透明图像作为画布
            rounded_img = Image.new("RGBA", (width, height), (0, 0, 0, 0))

            # 创建一个用于绘制圆角的蒙版
            mask = Image.new("L", (width, height), 0)  # "L" 表示灰度图，0 代表黑色（全透明）
            draw = ImageDraw.Draw(mask)

            # 绘制一个圆角矩形，其填充颜色为白色（255）代表不透明
            # 注意：绘制时要确保圆角矩形完全覆盖图片区域
            draw.rounded_rectangle((0, 0, width, height), radius=radius, fill=255)

            # 将原图与蒙版结合，实现圆角效果
            # paste 方法的第三个参数 mask 会根据蒙版的灰度值决定像素的透明度
            # 白色区域（255）保持原图，黑色区域（0）变为透明
            rounded_img.paste(img, mask=mask)
            # rounded_img.show()

            return rounded_img, mask

        except FileNotFoundError:
            print(f"错误: 找不到文件 '{input_path}'")
            return None
        except Exception as e:
            print(f"处理图片时发生错误: {e}")
            return None

    try:
        image = Image.open(input_path)
        image_size = image.size
        new_image = image.resize((int(image_size[0] * scale), int(image_size[1] * scale)))

        # new_image,mask = add_rounded_corners(new_image, 100)
        new_image, mask = add_rounded_shadow(new_image,50,offset=(0,0),border=50)



        # 模糊背景
        blurred_image = image.filter(ImageFilter.GaussianBlur(radius=blur_radius))
        b_size = blurred_image.size

        left = int(b_size[0] / 2 - new_image.size[0]/2)
        top = int(b_size[1] / 2 - new_image.size[1]/2)
        print(left,top)

        blurred_image.paste(new_image,(left,top), new_image)
        draw = ImageDraw.Draw(blurred_image)
        font_style = ImageFont.truetype("DingTalk Sans.ttf", 80, encoding="utf-8")
        text = "Canon"
        text_pos = font_style.getbbox(text)
        w,h = text_pos[2],text_pos[3]

        draw.text((blurred_image.width / 2 - w / 2, blurred_image.height - top/2 - h /2),text,fill=(255,255,255),font=font_style,align="right")
        blurred_image.show("hello")

        if output_path:
            blurred_image.save(output_path,quality=100,subsampling=0)


    except Exception as e:
        print(e)



start_time = time.perf_counter()
gaussian_blur_radius=400
box_blur_radius = 5
input_path = Path("C:\\Users\\Immortal Jreey\\Pictures\\壁纸")
output_path = Path("CenterOverlayFillet")
gaussian_blur_output_path = Path(f"GaussianBlurImage-{gaussian_blur_radius}")
box_blur_output_path = Path(f"BoxBlurImage-{box_blur_radius}")
if not output_path.exists():
    output_path.mkdir()

image_name = "IMG_9422.JPG"

gaussian_blur_center_overlay_imager(input_path / image_name, output_path/image_name,100)

print(f"程序执行耗时: {time.perf_counter() - start_time:.4f} 秒")
