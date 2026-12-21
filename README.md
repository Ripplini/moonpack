# MoonPack 🌙 角色包制作工具

把角色立绘变成桌面宠物角色包的小工具：自动裁透明边、切分三视图、生成清单文件、校验角色包、渲染预览图。纯 Python 编写，Windows、macOS、Linux 都能跑。

Turn character artwork into desktop-pet character packs: trim transparent borders, split sprite / three-view sheets, generate manifests, validate packs, and render previews. Pure Python, runs on Windows, macOS, and Linux.

## 功能

- **打包**：给它几张状态图，自动裁掉透明边，生成角色包文件夹和 `manifest.json` 清单
- **切分**：把三视图或精灵图按行列切成小图
- **裁边**：裁掉立绘四周的透明区域
- **校验**：检查角色包结构和图片是否合格
- **预览**：把所有状态图拼成一张预览图

## Features

- **Pack**: build a character pack folder with a `manifest.json` from state images, auto-trimmed
- **Split**: cut sprite / three-view sheets into cells
- **Trim**: crop transparent borders from artwork
- **Validate**: check pack structure and images
- **Preview**: render all states into one preview strip

## 安装

```bash
git clone https://github.com/NINI27888/moonpack.git
cd moonpack
pip install .
```

> 尚未发布到 PyPI，请从源码安装。
> Not on PyPI yet — please install from source.

## 用法

```bash
# 用状态图生成角色包（第一张是待机，之后依次是思考/工作/等待/完工/报错/点击）
moonpack pack idle.png thinking.png working.png done.png \
  -o my-pack --name 水水 --author 水水喵

# 切分三视图 / 精灵图
moonpack split three-view.png --cols 3 -o cells/

# 裁掉透明边
moonpack trim artwork.png -o trimmed.png

# 校验角色包
moonpack validate my-pack

# 生成预览图
moonpack preview my-pack -o preview.png
```

只有一张立绘也能用：`moonpack pack idle.png -o my-pack --name 我的角色`，缺失的状态由桌宠运行时自动回退到待机图。

## Usage

```bash
# Build a pack (first image is idle, then thinking/working/waiting/done/error/click)
moonpack pack idle.png thinking.png working.png done.png \
  -o my-pack --name Shuishui --author "Shuishui Miao"

moonpack split three-view.png --cols 3 -o cells/   # split a sheet
moonpack trim artwork.png -o trimmed.png           # trim transparent borders
moonpack validate my-pack                          # validate a pack
moonpack preview my-pack -o preview.png            # render a preview
```

One image is enough: missing states fall back to `idle.png` at runtime.

## 角色包格式

```
my-pack/
  manifest.json   # 清单：名字、作者、状态图、台词
  idle.png        # 待机（必需）
  thinking.png    # 思考中（可选）
  working.png     # 工作中（可选）
  waiting.png     # 等待确认（可选）
  done.png        # 完工（可选）
  error.png       # 报错（可选）
  click.png       # 被点击（可选）
```

示例素材用 `python examples/make_sprites.py` 生成，再按上面命令打包；仓库不存二进制图片。

## Pack Format

See the tree above: `manifest.json` plus one PNG per state; only `idle.png` is required. Generate the example sprites with `python examples/make_sprites.py`, then pack them with the command above. No binary images are stored in this repo.

## 开发

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## Development

Run the test suite with the command above. CI runs on Ubuntu, Windows, and macOS.

## 许可证

代码采用 MIT 许可证。角色形象与立绘素材（如水水）的版权归作者所有，不在 MIT 授权范围内。

Code is MIT licensed. Character artwork (e.g. Shuishui) is © its author and is not covered by the MIT license.
