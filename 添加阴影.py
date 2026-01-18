from PIL import Image, ImageDraw, ImageFilter
from pathlib import Path

def add_shadow_border(input_path, output_path, border_radius=20, border_width=4, shadow_offset=10, shadow_blur=5, shadow_color=(0, 0, 0, 100)):
    """
    给图片添加带有阴影的圆角边框。

    :param input_path: 输入图片的路径
    :param output_path: 输出图片的保存路径
    :param border_radius: 边框圆角的半径 (默认为 20)
    :param border_width: 边框宽度 (默认为 4)
    :param shadow_offset: 阴影偏移量 (默认为 10)
    :param shadow_blur: 阴影模糊半径 (默认为 5)
    :param shadow_color: 阴影颜色 (默认为半透明黑色 (0, 0, 0, 100))
    """
    try:
        # 打开输入图片
        img = Image.open(input_path).convert("RGBA")
        width, height = img.size

        # 计算包含阴影的总尺寸
        total_width = width + 2 * shadow_offset
        total_height = height + 2 * shadow_offset

        # 创建一个更大的画布，用于放置阴影和图片
        canvas = Image.new("RGBA", (total_width, total_height), (0, 0, 0, 0)) # 完全透明

        # --- 步骤 1: 创建阴影 ---
        # 创建一个用于阴影的图像
        shadow_img = Image.new("RGBA", (total_width, total_height), (0, 0, 0, 0))
        shadow_draw = ImageDraw.Draw(shadow_img)

        # 绘制阴影的圆角矩形（注意偏移）
        shadow_draw.rounded_rectangle(
            (
                shadow_offset,  # x0
                shadow_offset,  # y0
                total_width - shadow_offset,  # x1
                total_height - shadow_offset   # y1
            ),
            radius=border_radius,
            fill=shadow_color
        )

        # 对阴影应用模糊效果
        if shadow_blur > 0:
            shadow_img = shadow_img.filter(ImageFilter.GaussianBlur(radius=shadow_blur))

        # --- 步骤 2: 将阴影粘贴到画布上 ---
        canvas.paste(shadow_img, (0, 0), shadow_img) # 使用自身作为 alpha 通道

        # --- 步骤 3: 创建边框 ---
        # 创建一个与原图大小相同的图像
        border_img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        border_draw = ImageDraw.Draw(border_img)

        # 绘制边框的圆角矩形（不包含阴影偏移）
        border_draw.rounded_rectangle(
            (0, 0, width, height),
            radius=border_radius,
            outline=(255, 255, 255, 255), # 白色边框
            width=border_width
        )

        # --- 步骤 4: 将原图粘贴到画布上 ---
        # 先将原图放在阴影之上，但需要在阴影区域内部
        canvas.paste(img, (shadow_offset, shadow_offset), img) # 将原图放在阴影内部

        # --- 步骤 5: 将边框粘贴到画布上 ---
        # 边框需要位于原图上方，所以需要在原图之后粘贴
        canvas.paste(border_img, (shadow_offset, shadow_offset), border_img) # 使用边框的 alpha 通道

        # 保存结果
        if output_path:
            canvas.save(output_path)
            print(f"带阴影边框的图片已保存至: {output_path}")
        else:
            canvas.show()

    except FileNotFoundError:
        print(f"错误: 找不到文件 '{input_path}'")
    except Exception as e:
        print(f"处理图片时发生错误: {e}")



def add_shadow(
    input_path,
    offset=(10, 10),      # 阴影偏移 (x, y)
    background_color=(0, 0, 0, 0),
    shadow_color=(0, 0, 0, 150),
    border=20,
    blur_radius=10
) -> Image.Image:
    """
    给图片添加阴影效果
    """

    image = Image.open(input_path)

    if image.mode != "RGBA":
        image = image.convert("RGBA")

    # 原图尺寸
    width, height = image.size

    # 新画布尺寸
    total_width = width + abs(offset[0]) + 2 * border
    total_height = height + abs(offset[1]) + 2 * border

    # 创建透明背景
    background = Image.new("RGBA", (total_width, total_height), background_color)
    # background.show()
    mask = Image.new("L", (total_width, total_height), 0)  # "L" 表示灰度图，0 代表黑色（全透明）
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle((0, 0, total_width, total_height), radius=50, fill=255)

    # 创建阴影层
    shadow = Image.new("RGBA", image.size, shadow_color)

    # 计算阴影位置
    shadow_x = border + max(offset[0], 0)
    shadow_y = border + max(offset[1], 0)

    # 粘贴阴影并模糊
    background.paste(shadow, (shadow_x, shadow_y), shadow)
    # background.show()
    background = background.filter(ImageFilter.GaussianBlur(blur_radius))
    # background.show()
    # 计算原图位置
    image_x = border - min(offset[0], 0)
    image_y = border - min(offset[1], 0)

    # 粘贴原图
    background.paste(image, (image_x, image_y), image)

    # return background

    background.show()


from PIL import Image, ImageDraw, ImageFilter


def add_rounded_shadow(
    input_path,
    radius=50,
    offset=(10, 10),
    shadow_color=(0, 0, 0, 140),
    blur_radius=12,
    border=40,
    background_color=(0, 0, 0, 0),
) -> Image.Image:
    """
    给图片添加圆角 + 圆角阴影
    """
    image = Image.open(input_path)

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
    # rounded_image.show()
    # ---------- 3. 创建阴影层 ----------
    shadow = Image.new("RGBA", (width, height), shadow_color)
    shadow.putalpha(mask)

    # ---------- 4. 新画布 ----------
    total_width = width + abs(offset[0]) + 2 * border
    total_height = height + abs(offset[1]) + 2 * border
    canvas = Image.new("RGBA", (total_width, total_height), background_color)

    # ---------- 5. 粘贴并模糊阴影 ----------
    shadow_pos = (
        border + max(offset[0], 0),
        border + max(offset[1], 0),
    )
    canvas.paste(shadow, shadow_pos, shadow)
    canvas = canvas.filter(ImageFilter.GaussianBlur(blur_radius))

    # ---------- 6. 粘贴圆角图片 ----------
    image_pos = (
        border - min(offset[0], 0),
        border - min(offset[1], 0),
    )
    canvas.paste(rounded_image, image_pos, rounded_image)

    canvas.show()


# 使用示例

# --- 使用示例 ---
if __name__ == "__main__":
    input_image_path =  Path("E:\\2025-图片\\相机") # 替换为你的图片路径
    output_image_path = None  # 替换为你想保存的路径
    corner_radius = 50
    border_width = 5
    shadow_offset = 20
    shadow_blur = 200
    shadow_color = (0, 0, 0, 100) # 半透明黑色

    # add_shadow_border(input_image_path/ "IMG_9396.JPG", output_image_path, corner_radius, border_width, shadow_offset, shadow_blur, shadow_color)
    # add_shadow(input_image_path/ "IMG_9396.JPG")
    add_rounded_shadow(input_image_path/ "IMG_9396.JPG")