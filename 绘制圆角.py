from pathlib import Path

from PIL import Image, ImageDraw

def add_rounded_corners(input_path, output_path, radius=50):
    """
    给图片添加圆角效果。

    :param input_path: 输入图片的路径
    :param output_path: 输出圆角图片的保存路径
    :param radius: 圆角的半径 (默认为 50)
    """
    try:
        # 打开输入图片
        img = Image.open(input_path).convert("RGBA") # 确保图片为 RGBA 模式以支持透明度
        width, height = img.size

        # 创建一个与原图相同大小的透明图像作为画布
        rounded_img = Image.new("RGBA", (width, height), (0, 0, 0, 0))

        # 创建一个用于绘制圆角的蒙版
        mask = Image.new("L", (width, height), 0) # "L" 表示灰度图，0 代表黑色（全透明）
        draw = ImageDraw.Draw(mask)

        # 绘制一个圆角矩形，其填充颜色为白色（255）代表不透明
        # 注意：绘制时要确保圆角矩形完全覆盖图片区域
        draw.rounded_rectangle((0, 0, width, height), radius=radius, fill=255)


        # 将原图与蒙版结合，实现圆角效果
        # paste 方法的第三个参数 mask 会根据蒙版的灰度值决定像素的透明度
        # 白色区域（255）保持原图，黑色区域（0）变为透明
        rounded_img.paste(img, mask=mask)

        # 保存结果
        if output_path:
            rounded_img.save(output_path)
            print(f"圆角图片已保存至: {output_path}")
        else:
            rounded_img.show()

    except FileNotFoundError:
        print(f"错误: 找不到文件 '{input_path}'")
    except Exception as e:
        print(f"处理图片时发生错误: {e}")

# --- 使用示例 ---
if __name__ == "__main__":
    input_path = Path("E:\\2025-图片\\相机")

    corner_radius = 90 # 设置圆角半径

    add_rounded_corners(input_path/"IMG_9726.jpg", None, corner_radius)