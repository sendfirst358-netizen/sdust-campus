# 山东科技大学 · 三维数字校园

SDUST 3D Digital Campus · 青岛校区

## 打开与操作

直接双击 **SDUST.html**，使用支持 WebGL 2 的 Chrome 或 Edge 打开。页面内嵌场景、Three.js、导航控件和纹理，可只复制这个文件，离线运行。查看页面中的外部参考链接需要联网。

在线打开 [正门第一视角](https://sdust-campus.sendfirst358.workers.dev/#walk-1) 或 [校园全景](https://sdust-campus.sendfirst358.workers.dev/)。先在校园全景选中地标，再点「第一视角」，即可直接落到附近的室外位置。

### 第一视角

| 操作 | 效果 |
| --- | --- |
| F 或「第一视角」 | 进入步行模式。按 F 也可以回到地标的空中视角 |
| WASD、方向键、左侧摇杆 | 前后左右移动，左右方向键转身 |
| 鼠标或手指拖动、Q / E | 环视、低头或抬头。桌面双击画面可锁定鼠标，按 Esc 释放 |
| Shift 或「快跑」 | 普通步速约 1.58 米/秒，快跑约 5.4 米/秒 |
| 「走中轴」 | 从正门出发，沿泰山广场、墨水河桥和 J1 门廊走上图书馆台阶。可暂停、转头或加速，移动键和摇杆会接管方向 |
| 右上小地图或 M | 在地图上选择地标或可通行的空地。小屏幕上可滑动地图 |
| 「换地点」或 R | 选择新起点，或回到所选地标。每次重新定位都会清零里程 |
| 「返回全景」或 Home | 回到全校鸟瞰视图 |

### 鸟瞰导览

| 操作 | 效果 |
| --- | --- |
| 左键拖动、右键拖动、滚轮 | 旋转、平移、缩放 |
| 单指拖动、双指捏合或平移 | 触屏操作 |
| 点击地图标注或底部「地标」 | 飞往所选位置。「校园中轴」提供正门至图书馆的近景 |
| 右侧地图图标、指南针 | 全域俯视、调整到正北朝上 |
| 右上角播放、定位标记 | 自动导览、显示或隐藏地标名 |
| Home 或「校园全景」 | 返回初始视角。竖屏时相机会转向东南侧以展示校园长轴 |

## 文件

| 文件 | 内容 |
| --- | --- |
| SDUST.html | 可独立运行的展示页，含步行碰撞检测、实时水面、全景天空、雾、阴影、近景枝叶及接触遮蔽 |
| SDUST.blend | Blender 5.2.5 工程。9 个集合、16,660 个场景对象，含鸟瞰相机和三台行人相机。重复设施共享网格，建筑按区域与材质合批。可在实体视图使用顶点颜色查看 |
| SDUST.glb | glTF 2.0 模型，包含顶点色、PBR 参数及实例化扩展 EXT_mesh_gpu_instancing。请使用支持该扩展的查看器。动态水面和网页交互由 Three.js 提供 |
| SDUST-source.zip | Blender 建模脚本、网页源码、处理后的场地数据、地图快照和重建说明 |

## 建模依据与精度

每个场景单位代表 1 米，平地眼高为 1.66 米。按现有地图和公开实拍校准，未获得全校测绘成果，无法为每处建筑和地形提供实测 1∶1 的精度保证。左上角的距离为模型中到所选或附近地标中心的直线距离。自动步行路线约 450 米，图书馆南侧楼梯分为三段共 27 级，这些数值仅描述本模型。

**空间基准。** 道路、校园边界、校内水系、部分楼群和运动场依据 [OpenStreetMap 校区数据](https://www.openstreetmap.org/way/510567748) 建立。以南门附近的地图节点为局部原点，转换到米制平面后旋转约 13.7°，让校内主轴接近 Blender 正 Y 方向。用 [Esri World Imagery](https://www.arcgis.com/home/item.html?id=10df2279f9684e4a9f6a7f08febac2a9) 目视核对建筑群、操场、绿地与住宅排列。地图和衍生布局数据遵循 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)，© [OpenStreetMap 贡献者](https://www.openstreetmap.org/copyright)。

**重点地标。** 正门、J1 弧形主楼和中轴线参考[校方刊物的正面照片](https://www.sdust.edu.cn/__local/C/81/3B/DBE479F03D01B394A4855AE6D01_C301CB6E_1406589.pdf#page=2)与[会议手册中的校门及图书馆全景图](https://cmee.sdust.edu.cn/__local/0/DA/F9/BA63C6EE5E4CC26E1678EADB10D_3BF7B6E1_AB30E.pdf#page=5)。图书信息中心按[校方公布的主楼约 70 米、地上 13 层、裙楼 3 层](https://www.sdust.edu.cn/info/1034/6759.htm)控制体量，工程实训大楼采用[校方公布的地上 23 层、屋面约 93.9 米](https://www.sdust.edu.cn/info/1145/16534.htm)作参考。两栋建筑的立面另参照[校园建设实拍](https://www.sdust.edu.cn/info/1415/24659.htm)。

**景观。** 笔架山、半亩塘、墨水河、砚湖及泰山广场两侧的龙柱等参考[校方的校园景观介绍](https://www.sdust.edu.cn/info/1038/23802.htm)。查阅了[官方云游览](https://yyl.sdust.edu.cn/)的公开场景目录，全景图片访问受限，未进行逐点 VR 影像比对。没有收到另附的测绘图或实景照片。

**估算范围。** 这是面向校园浏览的室外景观重建。楼宇轮廓、楼层、楼号与具体用途并未逐一得到校方确认。普通教学楼、住宅和公寓采用模块化立面，部分楼位为适配道路而调整。山体高差、若水园水岸、桥廊、钟楼、亭坊、雕塑、运动场附属设施及绿化均有近似处理。树木、车辆、标牌和校外背景用于表达环境。不同年份的影像与校园现况可能有差异，局部细节可能有穿插。未建模室内空间，也未接入实时业务数据，不适合用于工程测量或精确路线导航。

**纹理出处。** 网页内嵌的通用材质取自 Poly Haven 的 [Asphalt 02](https://polyhaven.com/a/asphalt_02)、[Granite Tile](https://polyhaven.com/a/granite_tile)、[Concrete Pavement](https://polyhaven.com/a/concrete_pavement)、[Brick Wall 001](https://polyhaven.com/a/brick_wall_001)、[Aerial Grass Rock](https://polyhaven.com/a/aerial_grass_rock) 和 [Kloofendal 48d Partly Cloudy Pure Sky](https://polyhaven.com/a/kloofendal_48d_partly_cloudy_puresky)。这些素材用于表现路面、立面、植被和光照环境。校方照片仅作为造型参考。

## 验证

通过脚本检查 19 个地标与校园中轴共 20 个起点、往返步行路线、楼梯、桥梁和水体。碰撞检测使用实际网格与简化障碍轮廓，车辆、树冠及小型构件仍可能局部穿插。使用桌面浏览器离线测试步行、转向、地图和视角切换，竖屏触控采用浏览器模拟。校验 GLB 的顶点、法线、颜色、索引及实例数据，并验证网页解压后的模型与单独提供的 GLB 一致。
