import sys
from pathlib import Path

from PIL import Image, ImageOps


def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    input_path, output_path = map(Path, sys.argv[1:])
    # 统一转成小写再比较，但 .jpg 和 .jpeg 仍是两种不同的扩展名。
    input_extension = input_path.suffix.lower()
    output_extension = output_path.suffix.lower()
    allowed = {".jpg", ".jpeg", ".png"}
    if output_extension not in allowed:
        sys.exit("Invalid output")
    if input_extension not in allowed:
        sys.exit("Invalid input")
    if input_extension != output_extension:
        sys.exit("Input and output have different extensions")

    try:
        photo = Image.open(input_path)
    except FileNotFoundError:
        sys.exit("Input does not exist")
    except OSError:
        sys.exit("Could not open input image")

    # 从脚本所在的目录定位素材，切换终端目录后也能找到。
    shirt_path = Path(__file__).with_name("shirt.png")
    with photo, Image.open(shirt_path) as shirt:
        # fit 保持宽高比，居中裁切到和 T 恤素材一样大。
        mode = "RGBA" if output_extension == ".png" else "RGB"
        result = ImageOps.fit(photo.convert(mode), shirt.size)
        # 第三个参数是透明度遮罩，透明处保留原照片。
        result.paste(shirt, (0, 0), shirt)
        result.save(output_path)


if __name__ == "__main__":
    main()
