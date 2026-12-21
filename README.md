# MoonPack 🌙

把角色立绘变成桌面宠物角色包的小工具：自动裁透明边、切分三视图、生成 `manifest.json`、校验角色包、渲染预览图。纯 Python + Pillow，Windows / macOS / Linux 都能跑。

Turn character artwork into desktop-pet character packs: trim transparent borders, split sprite/three-view sheets, generate manifests, validate packs, render previews. Pure Python + Pillow, runs everywhere.

## 安装 Install

```bash
git clone <仓库地址>
cd moonpack
pip install .
```

> 尚未发布到 PyPI，请从源码安装。Not on PyPI yet — install from source.

## 用法 Usage

```bash
# 用状态图生成角色包（第一张是 idle，之后依次 thinking/working/waiting/done/error/click）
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

只有一张立绘也能用：`moonpack pack idle.png -o my-pack --name 我的角色`，缺失状态由桌宠运行时回退到 idle。

## 角色包格式 Pack Format

```
my-pack/
  manifest.json   # 名字、作者、状态图、台词
  idle.png        # 待机（必需）
  thinking.png    # Agent 思考中（可选）
  working.png     # Agent 工作中（可选）
  waiting.png     # 等用户确认（可选）
  done.png        # 完工（可选）
  error.png       # 报错（可选）
  click.png       # 被点击（可选）
```

示例见 `examples/shuishui-pack/`（其中的状态图为占位演示图，换成你自己的立绘即可）。

## 开发 Development

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## 许可证 License

代码为 MIT。角色形象与立绘素材（如水水）的版权归作者所有，不在 MIT 授权范围内。
Code is MIT. Character artwork is © its author and is not covered by the MIT license.
