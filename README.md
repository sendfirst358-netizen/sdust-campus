# 山东科技大学 · 三维数字校园

山东科技大学青岛校区的室外三维漫游。Blender 和 Python 生成米制模型，Three.js 在浏览器中渲染校园全景、近景植被和水面倒影。

**[浏览校园全景](https://sdust-campus.sendfirst358.workers.dev/) · [从正门步行](https://sdust-campus.sendfirst358.workers.dev/#walk-1) · [图书馆](https://sdust-campus.sendfirst358.workers.dev/#walk-4) · [砚湖](https://sdust-campus.sendfirst358.workers.dev/#walk-5)**

![从墨水河桥望向 J1 主教学楼和图书馆](outputs/SDUST-walk.jpg)

## 开始漫游

下载 [SDUST.html](outputs/SDUST.html)，用支持 WebGL 2 的 Chrome 或 Edge 打开。模型、纹理和脚本均已内嵌，可离线运行。

| 操作 | 效果 |
| --- | --- |
| F 或「第一视角」 | 在鸟瞰和步行之间切换 |
| WASD、Shift、鼠标拖动 | 移动、快跑、转头 |
| 手机左侧摇杆、滑动画面 | 移动、环视 |
| 「走中轴」 | 从正门穿过泰山广场、河桥和 J1 门廊，走到图书馆入口，途中可随时接管 |
| M 或右上角小地图 | 选择室外落点，也可用「换地点」前往 19 处地标 |

![青岛校区鸟瞰](outputs/SDUST-preview.jpg)

## 工程与重建

| 路径 | 内容 |
| --- | --- |
| [outputs/SDUST.blend](outputs/SDUST.blend) | 可编辑的 Blender 工程，含校园鸟瞰和三台行人相机 |
| [outputs/SDUST.glb](outputs/SDUST.glb) | glTF 2.0 模型，使用 EXT_mesh_gpu_instancing |
| [work/campus.py](work/campus.py) | Blender 建模入口，加载地标、教学楼、体育场、街景和植物模块 |
| [work/app.js](work/app.js)、[walk.js](work/walk.js)、[nav.js](work/nav.js) | 渲染、步行控制、地面高度与碰撞检测 |
| [work/REBUILD.md](work/REBUILD.md) | 依赖安装、构建、自动测试和静态部署步骤 |
| [work/Notes.md](work/Notes.md) | 完整操作指南、数据来源及精度说明 |

从仓库根目录运行以下命令可验证现有模型并测试中轴步行路线。开发环境使用 Node.js 24 和 Python 3。仅浏览网页时无需安装这些依赖。

```powershell
Set-Location work
npm ci
python -m pip install numpy
python validate.py
node navtest.mjs
```

## 数据与精度

场景中 1 个单位代表 1 米。建筑、地形和景观依据公开地图与实拍重建，部分位置与尺寸经过估算，仅用于浏览与展示。

地图数据 © [OpenStreetMap 贡献者](https://www.openstreetmap.org/copyright)，按 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 提供。材质来自 [Poly Haven](https://polyhaven.com/)。项目保留了 [Three.js 许可声明](THREE-LICENSE.txt)。
