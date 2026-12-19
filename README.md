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

需要批量出图、选座视角或全景时，可以用 Python 3.13 安装依赖：

```bash
uv venv --python 3.13 .venv
uv pip install --python .venv/Scripts/python.exe -r source/requirements.txt
```

常用入口：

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

> `source/build.py` 为场景构建源码，从零重建需要自行准备贴图缓存；如果只是查看、二创或渲染，直接用 Release 里的 `StarDream.blend` 即可。

## 目录说明

- `source/build.py` / `core.py`：主场景构建入口与通用建模工具
- `source/street.py` / `lobby.py` / `staircase.py` / `gallery.py` / `hall.py` / `backstage.py`：各区域建筑与室内建模
- `source/desk.py` / `visit.py` / `stills.py` / `pano.py` / `seatrender.py`：Blender 面板与渲染脚本
- `source/validation/`：尺寸、视线与净空校验脚本
- `source/Colab.ipynb`：Colab 渲染笔记本

## 协议与素材说明

- **代码（`source/`）**：[MIT License](LICENSE)
- **模型（`StarDream.blend`）与预览图**：[CC BY-NC-SA 4.0](LICENSE-ASSETS)，可免费下载学习与非商用二创，**禁止商业使用或倒卖**。
- **官方素材声明**：模型内包含的成员公式照、队徽、唱片封面、周边、海报和票面等素材版权归原权利人（上海丝芭文化传媒集团有限公司等）所有，仅作非商用同人记录，不在本仓库开源授权范围内。
- **外部开源材质**：部分表面 PBR 贴图与环境光（`aarfontein_dusk_4k.hdr` 及 `asphalt_02`、`brick_wall_001`、`concrete_wall_003`、`granite_tile`、`grey_plaster`、`grey_plaster_02`、`painted_metal_shutter`、`velour_velvet`、`wood_floor`、`wood_table`、`wooden_floor_01`）来自 [Poly Haven](https://polyhaven.com/)（CC0）。
