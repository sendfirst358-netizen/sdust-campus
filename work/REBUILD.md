# 山东科技大学 · 三维数字校园源码

直接查看时，只需打开随项目提供的 SDUST.html。源码包用于重新建模或改动网页。建议在空文件夹解压，避免重建时覆盖你编辑过的成果。

## 用现成的布局数据重建

开发环境采用 Windows、Blender 5.2.5、Python 3、Node.js 和 npm。Blender 自带 Python 与系统 Python 分工不同。下面的命令在解压目录的 PowerShell 运行。

```powershell
Set-Location work
python -m pip install numpy scipy pillow
npm ci
& 'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe' -b -t 8 --factory-startup -noaudio --python-exit-code 1 -P campus.py
python pack.py
python walkmap.py
node build.cjs
python validate.py
node navtest.mjs
node walktest.cjs move 3 4 5 18
node walktest.cjs mobile move deep 4
```

工序按上方顺序执行，任一步失败请先看该步报错。结果位于同级 outputs 目录。检查网页可执行 `node test.cjs 1 4 5 20`。脚本使用本机 Chrome 的无头模式，关闭网络后测试并在工作目录存放截图。

## 修改内容

- 网页样式和中文界面在 page.html，相机、Three.js 材质、自动导览和导航坐标在 app.js。网页构建依赖 Three.js r180 和 esbuild。模型已经打包后，单独改动这两个前端文件只需再次运行 `node build.cjs`。
- 第一视角的地标位置和朝向、行走速度、眼高与中轴路线见 walk.js。导航在 nav.js 中读取 GLB 里面的三角面和实例变换，用米制坐标进行地面插值及墙体、水面、台阶检测。修改模型或路线后请重新运行 navtest.mjs。小地图由 walkmap.py 按场地坐标绘制，包含简化的建筑轮廓。修改地标位置时请一起调整。
- foliage.js 在步行模式中替换近景植被。以 1024-tex 和 4096-tex 开头的六个 JPEG 是用于离线打包的 Poly Haven 素材，出处见说明。网页里的倒影、材质细节和植被细节由 Three.js 实时计算。
- 直接以 #walk-1、#walk-4、#walk-5、#walk-18 作为网址片段，可以从正门、图书馆、砚湖或梧桐大道启动。发布静态文件时，只需将生成的 SDUST.html 复制为 index.html。不要将工程目录整体上传。
- 若整页上传速度受限，可执行 `node build-web.cjs` 生成分文件版，运行 `node walktest.cjs http move deep 4 5` 测试。此时仅上传 cloudflare-web 目录的内容。该模式的模型由 10 段同源资源按序拼接，需通过 HTTP 或 HTTPS 访问。离线时仍请使用独立的 SDUST.html。
- campus.py 用 bpy 生成场景。hero.py、teach.py、parks.py、props.py 和 plants.py 分别负责地标、教学组团、园林与运动、街景和植被。save.py 保存工程和原型 GLB，pack.py 将原型和实例矩阵组装成带 EXT_mesh_gpu_instancing 扩展的 GLB，并生成屏幕中使用的地面遮蔽纹理。网页包内以 gzip 压缩模型。
- site.json 存放建筑布置、路网、水体和绿化数据，glyph.json 仅包含标识采用的字形几何。重建模型不需要获取外部地图或字体。
- 若要调整地图推算规则，可另装 `python -m pip install shapely matplotlib`，在带有 simhei.ttf 和 STXINGKA.TTF 的 Windows 系统运行 `python prep.py`。这会覆盖 site.json 和 glyph.json。geo.py 读取 campus.osm 快照，直接运行 geo.py 可生成示意底图。脚本内地物序号与此快照绑定，更换地图前需要重新匹配地物。
- campus.osm 为清理编辑元数据后的 OpenStreetMap 区域摘录。地图及衍生布局数据按 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 提供，© [OpenStreetMap 贡献者](https://www.openstreetmap.org/copyright)。原始卫星图、学校照片及字体文件均未随包分发。
