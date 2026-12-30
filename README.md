# 石家庄铁道大学校本部三维模型

**STDU-Campus-3D** · 北二环东路 17 号 · [下载 v1.0.0](https://github.com/YZB-127/STDU-Campus-3D/releases/tag/v1.0.0) · [重建说明](建模源文件/重建说明.md) · [署名与许可](NOTICE.md)

二教门前的地砖，凑近看是三种颜色的菱形，退几步就能看出一个个立方体。

我用 Blender 重建了石家庄铁道大学校本部。把镜头拉高，可以看清一教、沁园和图书馆沿校园中轴线排开。回到地面，还能找到学一食堂的圆弧玻璃、维客超市的下行扶梯，以及铁道实训场的 **7149 号东风 4 型机车**。

[![校本部全景，西侧为铁路、十八栋与西操场，南门向北依次为一教、沁园与图书馆](docs/images/P01.webp)](https://github.com/YZB-127/STDU-Campus-3D/releases/tag/v1.0.0)

## 下载

四个压缩包均可独立使用。想在校园里逛一圈，先下**离线导览**。想继续修改楼体，选 **Blender 主工程**。

| 下载 v1.0.0 | 大小 | 解压后怎么用 |
| --- | ---: | --- |
| [Blender 主工程](https://github.com/YZB-127/STDU-Campus-3D/releases/download/v1.0.0/STDU-Campus-3D-Blender.zip) | 195 MB | 用 Blender 5.3.1 打开 `STDU-Campus-3D.blend`。内含五个场景、预设相机、可编辑动画和可选的取景侧栏。 |
| [离线导览与图集](https://github.com/YZB-127/STDU-Campus-3D/releases/download/v1.0.0/STDU-Campus-3D-Tour.zip) | 507 MB | **完整解压**，用 Edge 或 Chrome 打开 `00_校园导览.html`。含 85 处可搜索地点、128 张原图、三维校园、平面地图和 PDF 图册。 |
| [轻量校园与十处地标 GLB](https://github.com/YZB-127/STDU-Campus-3D/releases/download/v1.0.0/STDU-Campus-3D-GLB.zip) | 42 MB | 打开 `铁大校本部_轻量版.glb` 查看校园。`地标模型` 目录可单独取用基教、南门、图书馆等分件模型。 |
| [地标单体与线稿动画](https://github.com/YZB-127/STDU-Campus-3D/releases/download/v1.0.0/STDU-Campus-3D-Extras.zip) | 114 MB | 在 `地标单体.blend` 顶栏切换十个场景。在 `从线稿到校园.blend` 中回到第 1 帧，播放 30 秒的建模演示。 |

GitHub 的 **Code → Download ZIP** 提供脚本和重建所需的西区底稿。成品在 [Releases](https://github.com/YZB-127/STDU-Campus-3D/releases)，可用 [SHA256SUMS.txt](https://github.com/YZB-127/STDU-Campus-3D/releases/download/v1.0.0/SHA256SUMS.txt) 核对四个压缩包。

**版本差异**　主工程保留了地标精修之后对校园道路、第九实验楼、校史馆、三号宿舍和维客超市等处的调整。泽园雕像与树木采用项目自建模型。脚本重建的是地标精修阶段的基础版，导览、图集、GLB 和单体工程也对应这个阶段。直接修改主工程不会自动更新其他文件。

## 从南门走到实训场

| 从南门望向一教 · P03 | 从沁园上空看图书馆 · P10 |
| --- | --- |
| ![南门校名与门楣，门后是一教](docs/images/P03.webp) | ![沁园双池和图书馆](docs/images/P10.webp) |
| **实训场机车 · P43** | **学一食堂圆弧玻璃与连廊 · P118** |
| ![东风4型机车7149号车头](docs/images/P43.webp) | ![学一食堂正门旁的弧形玻璃](docs/images/P118.webp) |

在导览的「机位图集」里输入上面的 P 编号可打开原图。在「三维校园」里搜索“基教”，点「单独查看」，可旋转楼体，再切换到南门、北门、竖窗或拱顶。切回「显示周边」即可看到楼前的路和相邻建筑。

[![在离线三维导览中单独查看基础教学大楼](docs/images/guide.png)](https://github.com/YZB-127/STDU-Campus-3D/releases/download/v1.0.0/STDU-Campus-3D-Tour.zip)

## 在 Blender 中编辑

- 顶栏选择「校园总览」看沙盘，选择「00 九实前庭」或「00 维客扶梯」看近景。切到「旧馆对照」可以看原来的体育馆和露天泳池。
- 在大纲视图搜楼名或编号，例如 `B02`、`E15`、`C01`。选中楼组的「整组移动」控制物，可以让楼体、门窗与屋面一起移动。五个场景共享大部分对象，建议先另存副本。
- 主工程打开时无需运行脚本。要按别名找楼或切换镜头，可在 Blender 文本编辑器中打开 [校园取景台.py](docs/校园取景台.py)，按 Alt + P，回到三维视图按 N 选择「铁大」。另有 [地点与机位索引](docs/校本部地点索引.csv)。
- 单位为米，原点位于十八栋中塔。沿校园轴线，+X 向南，+Y 向东，+Z 向上。

## 从源码重建

在仓库根目录打开 PowerShell。完整重建在 Windows、Python 3.14、Blender 5.3.1 上验证过。建议使用 Python 3.11 以上的 64 位环境。

```powershell
python -m pip install -r requirements.txt
python -X utf8 .\建模源文件\rebuild.py --walk-check
```

程序会新建 `工作\重建_时间戳`，结果是其中的 `校本部_重建.blend`。找不到 Blender 时，用 `--blender "完整路径\blender.exe"` 指定。要同时生成轻量模型、十个单体、线稿动画与取景工具，加 `--study`。只调整平面布局时，将 `--walk-check` 换成 `--geometry-only`，无需启动 Blender。

[重建说明](建模源文件/重建说明.md) 列出了字体、各楼组的脚本入口、出图与网页打包步骤。导览前端位于 [建模源文件/导览](建模源文件/导览)，光照、材质和集合由 [assemble.py](建模源文件/assemble.py) 装配。想试着改一栋楼，可以在 [academic.py](建模源文件/academic.py) 中搜索 `A04`，从第三教学楼的楼层与窗带开始。

## 还原范围与校对

这是个人制作的校本部外观复原，范围不含龙山校区。参考资料包括[学校官网](https://www.stdu.edu.cn/)、[铁大校园全景](https://www.redian720.com/pano/demo/sjztddx/?from=singlemessage)、[校本部骑行影像](https://www.douyin.com/video/7544285124527967540)和不同时期的航拍。看不清的背立面、屋顶设备、树位和部分楼高按画面估算，模型不具备实测、导航或施工精度。

如果你发现楼门朝向画反了，或者熟悉的小路少了个转弯，欢迎[提交 Issue](https://github.com/YZB-127/STDU-Campus-3D/issues/new)。写清楚**地点、观察方向和大致年份**，有机位编号或截图更好。这样更容易判断是模型画错了，还是校园后来变了。

## 许可

原创代码采用 [MIT](LICENSE)。原创模型、建模数据和渲染图采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)，允许署名后修改、分享与商用。使用时请附来源和许可链接，改动过的作品请说明修改。第三方内容及署名示例见 [NOTICE.md](NOTICE.md)。
