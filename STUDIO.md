# 巡水人走过田埂　｜　制作工作台

[返回影片](README.md)　·　[下载索引](DOWNLOADS.md)　·　[按镜头查资料](shots.csv)　·　[署名与许可](CREDITS.md)

![试镜台上的巡水人。背篓在左，锄头架在肩上。](waterkeeper.png)

**[下载巡水人的 Blender 工程，10.8 MB](https://github.com/jdciencnk24/where-the-water-leads/raw/refs/heads/main/Waterkeeper.blend)**

在 Blender 4.5 LTS 中打开，按空格。先盯着锄头末端看一遍，再看背篓下沿。脚已经着地，背篓还在动。肩、手、锄柄和背带之间的关系，都要跟着脚步调整。

这是正片最后一个章节里的人物。为了看清动作，给原始网格另搭了一个素色试镜台，配跟拍与全景两台摄影机。按 F12 试拍当前帧。工程可以单独打开。原片中的水田实景来自 Sandra Mosconi，摄影出处见[片尾及资料表](CREDITS.md)。人物是为远景创作的虚构角色。

143 组动作采样，每组 6,926 个顶点。步态源自 [Open Motion Project，Female1_B03_Walk1.bvh，ACCAD / The Ohio State University](https://accad.osu.edu/research/motion-lab/mocap-system-and-data)，原动作按 [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) 提供。本片重定向了动作，调整身高、路径、步频和手臂姿态，另建服饰与负重道具。请在复用时保留这项署名及改动说明。

## 先挑一个问题

| 问题 | 文件 | 读法 |
| --- | --- | --- |
| 水面上的倒影是怎么拍的？ | [制作源代码 ↓](https://github.com/jdciencnk24/where-the-water-leads/raw/refs/heads/main/27-Studio-Sources.zip) | 在 `work/feet_in_water.py` 找到两台摄影机的位置。再看 `carry.py` 如何让锄头随肩膀移动。 |
| 地图上为什么只有一根线，没有运水车的完整路线？ | [源码索引](SOURCE_INDEX.tsv) | 从 `soho.py` 读到 `postroad.py`。地图能标出两端，文献并没有记录车轮经过的每个路口。 |
| 一场雨怎样写成乐句？ | [音乐、字幕、摄影与对白数据 ↓](https://github.com/jdciencnk24/where-the-water-leads/raw/refs/heads/main/28-Production-Data.zip) | 听《星期六的雨》第 52 秒，对照 `score/Saturday-Rain.csv` 的 `wire-plot`。还可以把 MIDI 文件导入编曲软件。 |
| 哪里能直接查看 127 段剪辑？ | [剪辑台与配套影片](DOWNLOADS.md) | 用 02、26、32 号文件。另有分开的配乐、拟音与环境声、旁白，以及可编辑的中英字幕。 |
| 哪些数据会影响一朵浪花？ | [动作与模拟资料](DOWNLOADS.md) | 29 号包附有巡水人的网格与 MDD 缓存、145 个时刻的船首波面、盐滩颗粒和扬尘运动。 |

27 号包保留 1,103 个源码、着色器及模板文件，含多个制作阶段的试验。28 号包收录 18 份字幕、对白和摄影数据，以及六组共 2,611 个音符事件的记谱资料。乐谱是核对时间和音高的参考，原声混音请听影片或 09 号 FLAC。29 号包还收录了本页可单独下载的巡水人工程。

## 六个原有的 Blender 工程

| 编号 | 工程 | 从这里开始 |
| --- | --- | --- |
| 21 | 湖岸三机位 | 在同一段行走中切换远景、牵手和脚下。 |
| 22 | 一指之间 | 从第 2 场的掌心转向第 5 场的落水和第 6 场的三条水沟。 |
| 23 | 雨水暗房 | 从第 62 帧数一遍瓶子，到第 4 场观察根尖的水滴。 |
| 24 | 十五个音 | 对照第 1 场第 60 帧和第 3 场第 40 帧，看同一个音怎样再次响起。 |
| 25 | 六座摄影棚 | 试拍，再对照手册中的制作前后画面。保留了分水一场的早期方案。 |
| 26 | 全片剪辑台 | 需要同目录的两份关联影片。片内转场、标注与调色已合入视频。 |

[各版本下载与校验](DOWNLOADS.md)　·　[GitHub 发行文件](https://github.com/jdciencnk24/where-the-water-leads/releases)

工程供研究和改编流程时参考。请先读包内 README，再决定要运行哪些制作脚本。部分脚本在导入时会写入文件、调用其他程序或打开体积很大的数据。使用独立目录和副本。素材各有许可，作品没有统一的开源授权。受单独条款限制的摄影底片、采样库以及制作机缓存不随源码分发。

## English

[Download the standalone figure study](https://github.com/jdciencnk24/where-the-water-leads/raw/refs/heads/main/Waterkeeper.blend) · [Production sources](https://github.com/jdciencnk24/where-the-water-leads/raw/refs/heads/main/27-Studio-Sources.zip) · [Cue sheets, captions and music](https://github.com/jdciencnk24/where-the-water-leads/raw/refs/heads/main/28-Production-Data.zip)

Open the Blender scene and press Space. Watch the end of the hoe, then replay the shot watching the basket. The original animation is on a new inspection stage with two cameras. The motion is adapted from the Ohio State University ACCAD Open Motion Project, with changes to stride, reach, gesture, height and path. See the linked attribution above. Production sources are a study archive spanning multiple stages. Read the enclosed guides first and work in an isolated copy. Refer to the individual [credits and licences](CREDITS.md) for reuse.
