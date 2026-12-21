# 星梦剧院 · 嘉兴路 267 号

SNH48 星梦剧院（上海虹口 · 嘉兴路 267 号）的 Blender 三维模型与建模渲染代码，涵盖外街转角、一楼大厅与取票机、周边商店、咖啡区、楼梯与二楼照片墙、观众席、舞台灯光和后台。

视频：[《两天重建星梦剧院》（Bilibili）](https://www.bilibili.com/video/BV111mZzCE5G)


https://github.com/user-attachments/assets/852e484b-708f-4ffc-bf4f-d4fa4d1a83a2


[![嘉兴路与哈尔滨路转角](assets/preview/corner.jpg)](https://www.bilibili.com/video/BV111mZzCE5G)

| 一楼大厅 | 二楼照片墙 | 舞台 · 《花》 |
| :---: | :---: | :---: |
| ![一楼大厅](assets/preview/foyer.jpg) | ![二楼照片墙](assets/preview/gallery.jpg) | ![舞台](assets/preview/stage_hua.jpg) |

## 下载模型

模型文件 `StarDream.blend`（约 679 MB，贴图已打包）请在 [Releases](https://github.com/fickleee/snh48-theater/releases) 下载。

建议使用 **Blender 5.2** 打开：

- 直接用 Blender 打开 `StarDream.blend` 即可查看模型、切换相机或渲染。
- 把 `StarDream.blend` 放到仓库根目录后运行下面命令，可以在右侧面板顺带加载快捷机位和灯光切换：

```bash
blender StarDream.blend --python source/desk.py
```

## 脚本渲染

批量出图、选座视角和全景使用 Python 3.13 与 `bpy` 5.2.5。在仓库根目录创建环境并激活，以下以 Windows PowerShell 为例。

```powershell
uv venv --python 3.13 .venv
uv pip install --python .venv/Scripts/python.exe -r source/requirements.txt
.\.venv\Scripts\Activate.ps1
```

以下示例默认使用 NVIDIA GPU 和 OptiX。`visit.py` 和 `stills.py` 可通过 `--device CUDA` 切换后端，`seatrender.py` 支持用 `--cpu 8` 指定 8 个 CPU 线程。

```bash
# 渲染指定座位或机位（支持 on / dim / ice / hua / garden / radio 等灯光）
python source/visit.py StarDream.blend --view r0809 --cue hua --width 1920 --samples 32 --out Seat.jpg

# 渲染预设静帧
python source/stills.py StarDream.blend work/views corner foyer kiosk_policy gallery broadcast_hua

# 渲染 360° 全景
python source/pano.py StarDream.blend work/panos 6144 16 corner foyer kiosk_policy broadcast_hua

# 渲染选座视角
python source/seatrender.py StarDream.blend work/seating hua 2048 16 r0109 r0809
```

想用云端 GPU 渲染可以直接打开 [source/Colab.ipynb](source/Colab.ipynb) 并上传 `StarDream.blend`。

## 重建与校验

查看、二创或渲染可直接使用 Release 里的 `StarDream.blend`。想核对模型里的贴图、座号和机位，或测试灯光切换和三屏放映，可在上面的环境中运行以下命令。第二条会在 `work/controls` 生成测试片。

```bash
python source/audit.py StarDream.blend
python source/validation/controls.py StarDream.blend work/controls
```

- **从源码建模**需要准备贴图缓存和 Windows 字体。`source/build.py` 从空场景开始，`pack` 模式会写入根目录的 `StarDream.blend`，手动修改请另存。只有重新生成待场话题码贴图时，才需要为 `source/mc_topic.py` 另装 `qrcode`。
- **影片编码**使用 `source/master.py` 和 `source/encode.py`，需自备渲染帧和混音。母版的 90 秒时间轴与发布视频的剪辑不同。
- **专项校验**需要对应素材。`source/validation/flight.py` 需要单独的 `Flight.blend`。部分录播和网页导览测试还依赖原始视频、`tour/` 或 `views/`，这些文件未随仓库分发。

## 复原另一座建筑

上海这版最早多做了一段楼梯，照样能走到二楼。后来把上楼和回头拍的两段视频对着看，才发现走到 MVP 墙前，在同一个平台上掉头就能接着往上走。我们把这类返工的经验整理成了一个 [Blender 建筑实景复原 Skill](.agents/skills/blender-venue-reconstruction/SKILL.md)。

在 Codex 里选中 `$blender-venue-reconstruction`，说说你想去哪儿就行。

> 能不能也做个 GNZ48 星梦剧院？我想从门口一路走进去，找个座位坐下等开场。

Agent 会自己找资料。比如，进场视频里看不清的那扇门，可以去散场视频里找。想看观众席怎么排，可以翻翻成员在台上拍的合照。

换项目时，把整个 [`blender-venue-reconstruction` 目录](.agents/skills/blender-venue-reconstruction/)复制到新项目的 `.agents/skills/` 下，无需下载上海模型。也可以直接看[怎么找资料和定尺寸](.agents/skills/blender-venue-reconstruction/references/survey.md)、[建模与动线](.agents/skills/blender-venue-reconstruction/references/geometry.md)、[材质与灯光](.agents/skills/blender-venue-reconstruction/references/appearance.md)和[镜头与渲染](.agents/skills/blender-venue-reconstruction/references/rendering.md)。

## 目录说明

- `source/build.py` / `core.py`：主场景构建入口与通用建模工具
- `source/street.py` / `lobby.py` / `staircase.py` / `gallery.py` / `hall.py` / `backstage.py`：各区域建筑与室内建模
- `source/desk.py` / `visit.py` / `stills.py` / `pano.py` / `seatrender.py`：Blender 面板与渲染脚本
- [`source/lenses.py`](source/lenses.py) 管理机位、场灯与天气切换，[`source/endcam.py`](source/endcam.py) 定义片尾退轨和飞行路径，[`source/encode.py`](source/encode.py) 负责分镜编码、拼接和帧数校验
- `source/validation/`：尺寸、视线与净空校验脚本
- `source/Colab.ipynb`：Colab 渲染笔记本

## 协议与素材说明

- **代码（`source/`）**：[MIT License](LICENSE)
- **模型（`StarDream.blend`）与预览图**：[CC BY-NC-SA 4.0](LICENSE-ASSETS)，可免费下载学习与非商用二创，**禁止商业使用或倒卖**。
- **官方素材声明**：模型内包含的成员公式照、队徽、唱片封面、周边、海报和票面等素材版权归原权利人（上海丝芭文化传媒集团有限公司等）所有，仅作非商用同人记录，不在本仓库开源授权范围内。
- **外部开源材质**：部分表面 PBR 贴图与环境光（`aarfontein_dusk_4k.hdr` 及 `asphalt_02`、`brick_wall_001`、`concrete_wall_003`、`granite_tile`、`grey_plaster`、`grey_plaster_02`、`painted_metal_shutter`、`velour_velvet`、`wood_floor`、`wood_table`、`wooden_floor_01`）来自 [Poly Haven](https://polyhaven.com/)（CC0）。
