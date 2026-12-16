# CS50P Problem Set 6 · File I/O

Harvard CS50P 第六章共四题。下文为中文题意整理，脚本是带中文注释的学习参考。题目及样例素材来自 [CS50P 官方 Pset 6](https://cs50.harvard.edu/python/psets/6/)，课程材料采用 [CC BY-NC-SA 4.0](https://cs50.harvard.edu/python/license/)。

在 VS Code 终端进入本目录。如果当前解释器缺少依赖，先运行 `python -m pip install -r requirements.txt`。

## 1. Lines of Code · `lines.py`

接收**一个**命令行参数，参数是以 `.py` 结尾的文件名或路径。逐行读取文件，只输出代码行数。

- 只含空白的行不计数。
- 去掉前导空白后，以 `#` 开头的行不计数。
- 行尾带注释的代码行仍计数。文档字符串按代码行处理。
- 参数数量不对、扩展名不对或者找不到文件，使用 `sys.exit` 退出。官方自测示例的错误信息为 `Too few command-line arguments`、`Too many command-line arguments`、`Not a Python file` 和 `File does not exist`。

自测时，可以写一个临时 Python 文件，放入一行文档字符串、一个空行、一行缩进注释和一行 `print("hi")  # note`。运行后应输出 `2`。也可直接运行 `python lines.py lines.py`。[官方题目](https://cs50.harvard.edu/python/psets/6/lines/)

## 2. Pizza Py · `pizza.py`

接收**一个**以 `.csv` 结尾的菜单文件路径。把第一行作为表头，保留后续数据和顺序，用 `tabulate` 的 `grid` 格式输出带边框的文本表格。

- 参数数量不对、扩展名不对或输入文件不存在时，使用 `sys.exit` 退出。
- 表格中的标题、价格和每行菜单来自输入 CSV。
- 官方样例 `regular.csv` 与 `sicilian.csv` 已放在本目录。

运行 `python pizza.py sicilian.csv`，应看到 `Sicilian Pizza`、`Small`、`Large` 三列，以及数据行如 `Cheese`、`$25.50`、`$39.95`。也可用 `regular.csv` 复测。[官方题目](https://cs50.harvard.edu/python/psets/6/pizza/)

## 3. Scourgify · `scourgify.py`

接收**两个**命令行参数，第一个是输入 CSV，第二个是输出 CSV。输入表头是 `name,house`，姓名字段格式为“姓, 名”，可以假定每个学生都有名和姓。把姓名拆开，输出列按 `first,last,house` 排列；学院值和行顺序保持原样。

输入 `"Potter, Harry",Gryffindor` 转换后的数据行为 `Harry,Potter,Gryffindor`。CSV 引号里的逗号属于字段内容，先用 `csv` 模块读出完整姓名，再拆分姓名。

参数数量不对或输入无法读取时，通过 `sys.exit` 报错，例如 `Could not read missing.csv`。本目录已有官方 `before.csv`，运行 `python scourgify.py before.csv after.csv` 即可生成结果。[官方题目](https://cs50.harvard.edu/python/psets/6/scourgify/)

## 4. CS50 P-Shirt · `shirt.py`

接收**两个**命令行参数，依次为输入照片和输出图片路径。用 Pillow 打开照片，用 `ImageOps.fit` 的默认参数缩放并居中裁切到和 `shirt.png` 同样的尺寸，再用 T 恤图的透明度作为遮罩进行叠加，保存到输出路径。

- 输入和输出都只能用 `.jpg`、`.jpeg` 或 `.png`，允许大小写差异。
- 忽略大小写后，输入输出扩展名必须一致。`in.JPG` 与 `out.jpg` 合法，`in.jpg` 与 `out.jpeg` 不一致。
- 参数数量不对、扩展名非法、扩展名不一致或输入文件不存在时，用 `sys.exit` 退出。
- 官方透明素材 `shirt.png` 和演示照片已下载。运行 `python shirt.py muppets/before1.jpg after1.jpg`，在 VS Code 打开结果即可对比。

[官方题目和原图示例](https://cs50.harvard.edu/python/psets/6/shirt/)

## 官方检查命令

可在配置好 `check50` 的 CS50 环境中，针对每道题运行对应命令。

```bash
check50 cs50/problems/2022/python/lines
check50 cs50/problems/2022/python/pizza
check50 cs50/problems/2022/python/scourgify
check50 cs50/problems/2022/python/shirt
```
