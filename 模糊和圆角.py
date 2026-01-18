from PIL import Image, ImageFilter, ImageDraw, ImageEnhance
import numpy as np

def add_rounded_shadow_frame_and_blur_background(input_path, output_path):
    # 打开图像
    img = Image.open(input_path)
    img = img.convert("RGBA")  # 转为 RGBA 以便处理透明度

    # 创建一个空白的 RGBA 图像作为结果
    result = Image.new("RGBA", img.size, (0, 0, 0, 0))

    # 步骤 1: 模糊背景（整个图像）
    blurred_bg = img.filter(ImageFilter.GaussianBlur(radius=100))

    # 步骤 2: 提取前景（这里我们假设前景是清晰的部分，用边缘检测或手动选择区域）
    # 这里简化处理：我们直接从原始图像中提取“前景”——即最清晰的区域
    # 使用简单的亮度阈值或颜色分割（实际应用可更复杂）

    # 方法：通过色彩和位置判断前景（例如，橙色叶子区域）
    # 简化方式：我们只保留中间区域的清晰部分（模拟人眼焦点）
    width, height = img.size
    center_x, center_y = width // 2, height // 2
    radius = min(width, height) // 2.5  # 圆形区域半径

    # 创建遮罩（mask），只保留中心圆形区域
    mask = Image.new("L", img.size, 0)
    draw = ImageDraw.Draw(mask)
    draw.ellipse((center_x - radius, center_y - radius,
                  center_x + radius, center_y + radius), fill=255)

    # 将原始图像与遮罩混合，得到前景
    foreground = Image.new("RGBA", img.size, (0, 0, 0, 0))
    foreground.paste(img, mask=mask)

    # 步骤 3: 添加圆角阴影框
    # 创建一个圆角矩形的边框，带有阴影
    border_radius = 20
    shadow_offset = 10
    shadow_color = (0, 0, 0, 80)  # 半透明黑色阴影

    # 创建阴影层
    shadow_layer = Image.new("RGBA", (width + 2*shadow_offset, height + 2*shadow_offset), (0, 0, 0, 0))
    shadow_draw = ImageDraw.Draw(shadow_layer)

    # 绘制带阴影的圆角矩形
    shadow_draw.rounded_rectangle(
        (shadow_offset, shadow_offset, width + shadow_offset, height + shadow_offset),
        radius=border_radius,
        fill=shadow_color
    )

    # 创建主框（白色/浅色边框）
    frame_layer = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    frame_draw = ImageDraw.Draw(frame_layer)
    frame_draw.rounded_rectangle(
        (0, 0, width, height),
        radius=border_radius,
        outline=(255, 255, 255, 255),  # 白色边框
        width=4
    )

    # 合成：背景模糊 + 前景 + 阴影框
    # 先合并模糊背景和前景
    combined = Image.new("RGBA", img.size, (0, 0, 0, 0))
    combined.paste(blurred_bg, (0, 0))
    combined.paste(foreground, (0, 0), foreground)

    # 将合成后的图像贴到阴影层上
    shadow_layer.paste(combined, (shadow_offset, shadow_offset), combined)

    # 最后保存
    shadow_layer.save(output_path)

# 使用示例
add_rounded_shadow_frame_and_blur_background("test_pic.png", "output_with_shadow.png")