# 星梦剧院 · 嘉兴路 267 号（SNH48 Star Dream Theater 3D）

基于 **Blender 5.2 + Python (`bpy`)** 程序化构建的 **SNH48 星梦剧院**（上海虹口 · 嘉兴路 267 号）全场景三维模型与渲染源码，包含外街建筑立面、一楼大厅与自助取票机、周边商店、唱片墙、咖啡区、楼梯与二楼成员公式照/荣誉毕业生墙、观众席（343 个模拟席位坐标）、舞台灯光系统与后台空间。

![雨后嘉兴路与哈尔滨路转角](assets/preview/corner.jpg)

| 一楼大厅与前台 | 二楼照片墙与走廊 | 舞台 · 《花》红月场景 |
| :---: | :---: | :---: |
| ![一楼大厅](assets/preview/foyer.jpg) | ![二楼照片墙](assets/preview/gallery.jpg) | ![舞台红月](assets/preview/stage_hua.jpg) |

---

## 获取 3D 模型

成品工程文件 **`StarDream.blend`**（约 679 MB，已打包全部 266 张场景贴图，开箱即用）随 GitHub Release 分发，不直接存放在 Git 历史中：

- 前往 **[Releases](https://github.com/fickleee/snh48-theater/releases)** 下载 `StarDream.blend`
- 文件大小：`711,675,098` bytes
- SHA-256：`59ba22755ef1b43cde92858d02e6404a37b96d1313abf30a25466cea3d7f9881`

### 在 Blender 中打开

建议使用 **Blender 5.2.5**（或更高 5.2.x 版本）：

1. **直接打开**：将 `StarDream.blend` 下载到本仓库根目录，直接用 Blender 打开即可自由漫游、查看材质与灯光、切换预设相机或自行渲染。
2. **启用内置快捷面板（推荐）**：在仓库根目录通过命令行启动，会在 3D 视口右侧自动加载「星梦剧院」专属机位与灯光控制面板（若有 NVIDIA 显卡会自动启用 Cycles OptiX）：

```bash
blender StarDream.blend --python source/desk.py
```

---

## 命令行渲染与二次开发

如果希望批量渲染指定机位、选座视角或全景图，或在 Google Colab 云端 GPU 上渲染，可按以下方式配置环境。

### 1. 本地 Python 环境（Python 3.13 + `bpy`）

```bash
uv venv --python 3.13 .venv
uv pip install --python .venv/Scripts/python.exe -r source/requirements.txt
```

也可以直接通过 Blender 自带命令行调用脚本（`blender -b StarDream.blend --python ...`）。

### 2. 常用渲染脚本

- **渲染任意机位 / 指定座位静帧**（支持灯光 cue：`on` / `dim` / `ice` / `hua` / `garden` / `radio` 等）：

```bash
python source/visit.py StarDream.blend --view r0809 --cue hua --width 1920 --samples 32 --out Seat.jpg
python source/visit.py StarDream.blend --view kiosk_policy --cue on --width 1920 --samples 32 --out Kiosk.jpg
```

- **批量渲染预设静帧**：

```bash
python source/stills.py StarDream.blend work/views corner foyer kiosk_policy gallery broadcast_hua
```

- **渲染 360° 等距柱状全景图**：

```bash
python source/pano.py StarDream.blend work/panos 6144 16 corner foyer kiosk_policy broadcast_hua
```

- **渲染 343 个选座视角**：

```bash
python source/seatrender.py StarDream.blend work/seating hua 2048 16 r0109 r0809
```

- **在 Google Colab 上渲染**：直接打开 [source/Colab.ipynb](source/Colab.ipynb)，上传 `StarDream.blend` 后即可在云端 GPU（L4 / A100 / T4）上选位出图。

> **关于从零运行 `source/build.py`**：`source/build.py` 完整记录了整座剧院的程序化建模逻辑，但从零重建 `.blend` 需要在本地缓存目录（`THEATER_CACHE`）预先准备外部 PBR 贴图与参考图像。若目标是查看、二创或渲染，直接下载 Release 中的已打包成品 `StarDream.blend` 即可。

---

## 仓库结构

```text
.
├── assets/preview/      # 最新模型渲染预览图
├── source/
│   ├── build.py         # 完整场景程序化构建入口
│   ├── core.py          # 几何、材质节点、PBR 与通用工具
│   ├── street.py        # 嘉兴路 / 哈尔滨路外街、立面与雨后夜景
│   ├── lobby.py         # 一楼大厅、前台、取票机、周边柜、唱片墙与咖啡区
│   ├── staircase.py     # 楼梯、MVP 墙与过渡空间
│   ├── gallery.py       # 二楼四队公式照墙与荣誉毕业生墙
│   ├── hall.py          # 剧场观众席、座椅、舞台结构与三屏布局
│   ├── backstage.py     # 后台候场区与化妆间
│   ├── desk.py          # Blender 交互快捷面板入口
│   ├── visit.py         # 任意机位/选座静帧渲染
│   ├── pano.py          # 360° 全景批量渲染
│   ├── seatrender.py    # 343 个席位视角渲染
│   ├── Colab.ipynb      # Google Colab 云端渲染笔记本
│   ├── validation/      # 建筑尺寸、净空、视线、票根与灯光校验脚本
│   ├── *.json           # 队徽、唱片、铭牌、席位与表面材质元数据
│   └── requirements.txt # Python 依赖清单
├── LICENSE              # 源码协议（MIT）
└── LICENSE-ASSETS       # 3D 模型与渲染图协议（CC BY-NC-SA 4.0）及第三方素材声明
```

---

## 外部开源素材致谢

本模型中的部分表面材质与环境光照来自 **[Poly Haven](https://polyhaven.com/)**（[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) 公共领域授权），并已打包在 `StarDream.blend` 中：

- 环境光 HDRI：`aarfontein_dusk_4k.hdr`
- PBR 材质（11 套）：`asphalt_02`、`brick_wall_001`、`concrete_wall_003`、`granite_tile`、`grey_plaster`、`grey_plaster_02`、`painted_metal_shutter`、`velour_velvet`、`wood_floor`、`wood_table`、`wooden_floor_01`

---

## 开源协议与版权声明

本项目采用 **代码与模型分离的双协议**：

- **源码（`source/`）**：采用 [MIT License](LICENSE)。
- **3D 模型（Release 中的 `StarDream.blend`）与渲染预览图（`assets/preview/`）**：采用 [CC BY-NC-SA 4.0](LICENSE-ASSETS)（署名 — 非商业性使用 — 相同方式共享）。欢迎粉丝与创作者免费下载、学习、渲染同人图/视频或进行非商业二次创作；**严禁用于任何商业用途或倒卖模型**。
- **第三方官方素材版权归属声明**：本项目为非商业同人建筑复原记录。模型贴图中包含的成员公式照、队徽、唱片封面、周边商品图、海报、票面样式及活动宣传画面等视觉内容，其知识产权均归原权利人（上海丝芭文化传媒集团有限公司及相关版权方）所有，**不在本项目的 MIT / CC 开源授权范围内，请勿单独提取或用于任何商业用途**。
