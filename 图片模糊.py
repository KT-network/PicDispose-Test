import time

from PIL import Image, ImageFilter
from pathlib import Path

def gaussian_blur_image(input_path, output_path, blur_radius=10):
    """
    对图片进行高斯模糊并保存。

    :param input_path: 输入图片的路径
    :param output_path: 输出模糊图片的保存路径
    :param blur_radius: 高斯模糊的半径 (默认为 10)
    """
    try:
        # 打开输入图片
        image = Image.open(input_path)
        print(f"原始图片尺寸: {image.size}")

        # 应用高斯模糊滤镜
        blurred_image = image.filter(ImageFilter.GaussianBlur(radius=blur_radius))

        # 保存模糊后的图片
        blurred_image.save(output_path)
        print(f"模糊图片已保存至: {output_path}")

    except FileNotFoundError:
        print(f"错误: 找不到文件 '{input_path}'")
    except Exception as e:
        print(f"处理图片时发生错误: {e}")


def box_blur_image(input_path, output_path,radius=10):
    try:
        # 打开输入图片
        image = Image.open(input_path)
        print(image.getexif())
        print(f"原始图片尺寸: {image.size}")
        return

        # 应用高斯模糊滤镜
        blurred_image = image.filter(ImageFilter.BoxBlur(radius=gaussian_blur_radius))

        # 保存模糊后的图片
        blurred_image.save(output_path)
        print(f"模糊图片已保存至: {output_path}")

    except FileNotFoundError:
        print(f"错误: 找不到文件 '{input_path}'")
    except Exception as e:
        print(f"处理图片时发生错误: {e}")



start_time = time.perf_counter()
gaussian_blur_radius=400
box_blur_radius = 5
input_path = Path("E:\\2025-图片\\相机")
gaussian_blur_output_path = Path(f"GaussianBlurImage-{gaussian_blur_radius}")
box_blur_output_path = Path(f"BoxBlurImage-{box_blur_radius}")
if not gaussian_blur_output_path.exists():
    gaussian_blur_output_path.mkdir()
if not box_blur_output_path.exists():
    box_blur_output_path.mkdir()

for file in input_path.rglob("*.*"):
    # gaussian_blur_image(input_path=file, output_path=gaussian_blur_output_path / file.name, blur_radius=gaussian_blur_radius)

    box_blur_image(input_path=file, output_path=box_blur_output_path / file.name, radius=box_blur_radius)
print(f"程序执行耗时: {time.perf_counter() - start_time:.4f} 秒")
