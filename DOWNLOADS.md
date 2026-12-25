# 循水而行　｜　哪一份适合我？

**[直接下载随身版，完整 9 分 53 秒，约 100 MB](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0/01-Film-Headphones.mp4)**

手机或流量有限时选 **01**。电脑上看、选英文字幕或切换声音时选 [**02 高清版，约 842 MB**](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0/02-Film-HD.mp4)。这两份都可以单独播放。

**制作资料可以从[工作台](STUDIO.md)进入。** [巡水人 Blender 试镜工程](Waterkeeper.blend)、[制作源码](27-Studio-Sources.zip)和[配乐、字幕、数据](28-Production-Data.zip)也随仓库提供。

四组发行共 151 个附件，合计 31.766 GB。只看电影，下载一个版本就够了。

[影片与放映厅](https://github.com/jdciencnk24/where-the-water-leads/releases/tag/v1.0.0)　·　[Blender 工程与制作素材](https://github.com/jdciencnk24/where-the-water-leads/releases/tag/v1.0.0-studio)　·　[4K 与三片连映](https://github.com/jdciencnk24/where-the-water-leads/releases/tag/v1.0.0-screen)　·　[数字影院 DCP](https://github.com/jdciencnk24/where-the-water-leads/releases/tag/v1.0.0-cinema)

- 课堂上想从脚印讲到分水木，可带上 **02、10、11**，配合[镜头表](shots.csv)回到每个出处。
- 想连看三部，选 **33**。想单独看两部雨的短片，选 **03、04**。
- 电视上看带中文字幕的 4K 版，选 **31**。具备 HEVC Main 10 播放能力、想自由切换字幕时选 **32**。
- 想在 Blender 里逐镜头查看剪辑，选 **02、26、32**。查看分水、雨滴或钢琴的独立工程，选对应的 **22、23、24**。
- **41** 供数字影院整包导入。请先下载[全部 80 卷](#part-41)，解包后读 `Cinema/放映说明.md`，保留原有文件名和目录。

**English** · [Full film, headphones](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0/01-Film-Headphones.mp4) · [HD with English subtitles](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0/02-Film-HD.mp4) · [English SRT](film.en.srt). For 4K with selectable English subtitles, choose 32. Use 33 for the complete three-film screening. Each numbered item has its own link below. Download all volumes of a split ZIP and open the first in 7-Zip, or use the standalone Python tool. Read [credits and licences](CREDITS.md) before reusing individual materials.

## 只下载要看的部分

直接点击下表中需要的文件名即可。单个 MP4、M4A 或 FLAC 无需解压。单个 ZIP 可以正常解压。分卷包的各卷请放在同一目录，文件名保持不变，用支持分卷的解压工具打开 `.zip.001`。每个编号是一部独立的作品或一组相关资料，各编号的分卷请分开处理。

如果希望放映厅、手册和剪辑台认出影片，建议用 [get_film.py](https://github.com/jdciencnk24/where-the-water-leads/raw/refs/heads/main/get_film.py) 恢复中文文件名和相对位置。手动操作时，在 [releases.json](releases.json) 找到该编号下的 `members` → `path`，按这个路径保存文件即可。

## 自动下载与检查

把 [get_film.py](https://github.com/jdciencnk24/where-the-water-leads/raw/refs/heads/main/get_film.py) 存到电脑。工具使用 Python 3.9 或更新版本的标准库，无需安装其他包或登录 GitHub。可先读[代码](get_film.py)。在它所在的目录执行下列命令中的一条。部分系统需要把 `python` 换成 `python3` 或 `py`。

```text
python get_film.py
python get_film.py 01
python get_film.py hd
python get_film.py 31
python get_film.py 02 26 32
```

第一条只列目录。第二条下载完整随身版。第三条下载高清正片、放映厅及两本手册。第四条下载 4K 正片的全部分卷，校验后还原。第五条备好剪辑台及关联影片。多次执行可逐渐补齐。放映厅及手册中未下载的影片与工程链接需补齐相应编号才可打开。

默认目录为 `Where-the-Water-Leads`。可以用 `-d` 改位置，遇到网络中断可重复同一条命令。工具保留下载到一半的临时文件，支持服务器允许的断点续传。遇到同名且内容不同的文件会停止，请保留自己修改过的工程并选择空目录。工具不会启动解包后的程序或执行工程中的脚本。

```text
python get_film.py -d MyScreening 02 10 11
python get_film.py --verify -d MyScreening 02 10 11
python get_film.py --offline MyDownloads -d MyScreening 31
python get_film.py --offline MyDownloads --test-parts 31
```

第一行指定放映目录。第二行只读校验这个目录。第三行从已下载的分卷目录还原 4K 影片。第四行离线校验分卷以及卷内影片，不写出副本。

### 把整套带走

`python get_film.py all` 对应下表中全部 151 个附件，下载约 31.766 GB。还原后的文件约 31.817 GB。工具保留 `.volumes` 中的压缩包和分卷，另占约 27.866 GB。请预留约 62 GB 空间，选用能够存放大于 4 GB 单文件的磁盘。若要一并保留本仓库中的说明和资料，请另存一份仓库源码。

- [ASSETS.sha256](ASSETS.sha256) 针对英文下载文件名，直接核对各卷。
- [SHA256SUMS.txt](SHA256SUMS.txt) 针对恢复后的放映目录。影院文件另由 `Cinema/SHA256SUMS.txt` 核对。公开副本的六个 Blender 工程已去掉本机路径，校验值与制作机上的原始工程不同。
- [releases.json](releases.json) 对应每一个下载文件与还原路径，含字节数及 SHA-256，便于自行核对。
- Blender 工程使用 4.5.12 LTS 制作。打开后想改动，请先另存一个工作副本。

## [影片与放映厅 / Films & companion materials](https://github.com/jdciencnk24/where-the-water-leads/releases/tag/v1.0.0)

| 编号 | 内容 | 下载量 | 文件 |
| :--- | :--- | ---: | :--- |
| 01 | 正片 · 随身耳机版 / Film for headphones | 99.9 MB | [01-Film-Headphones.mp4](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0/01-Film-Headphones.mp4) |
| 02 | 正片 · 高清双音轨 / HD, two mixes | 841.7 MB | [02-Film-HD.mp4](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0/02-Film-HD.mp4) |
| 03 | 四十二瓶雨 / Forty-Two Bottles of Rain | 1.134 GB | [03-Forty-Two-Bottles.mp4](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0/03-Forty-Two-Bottles.mp4) |
| 04 | 星期六的雨 / Saturday Rain | 645.7 MB | [04-Saturday-Rain.mp4](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0/04-Saturday-Rain.mp4) |
| 05 | 一只手的尺度 · 影像手记 / Behind the scenes | 298.1 MB | [05-Behind-The-Scenes.mp4](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0/05-Behind-The-Scenes.mp4) |
| 06 | 电车开走以后 / After the Tram | 280.4 MB | [06-After-The-Tram.mp4](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0/06-After-The-Tram.mp4) |
| 07 | 先导片 · 放映版 / Trailer | 106.4 MB | [07-Trailer.mp4](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0/07-Trailer.mp4) |
| 08 | 耳机连映 / Programme audio | 40.1 MB | [08-Programme-Audio.m4a](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0/08-Programme-Audio.m4a) |
| 09 | 电影原声 / Original music | 78.7 MB | [09-Original-Music.flac](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0/09-Original-Music.flac) |
| 10 | 放映厅、海报、索引、镜头表和中英字幕 / Screening room & extras | 5.9 MB | [10-Screening-Room.zip](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0/10-Screening-Room.zip) |
| 11 | 观影手册、随片手记 / Two interactive guides | 147.5 MB | [11-Guides.zip](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0/11-Guides.zip) |

## [制作与剪辑 / Studio materials](https://github.com/jdciencnk24/where-the-water-leads/releases/tag/v1.0.0-studio)

| 编号 | 内容 | 下载量 | 文件 |
| :--- | :--- | ---: | :--- |
| 21 | 湖岸三机位 / Lakeshore cameras | 413.8 MB | [21-Lakeshore.zip](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-studio/21-Lakeshore.zip) |
| 22 | 一指之间 / Water divider | 315.3 MB | [22-Water-Divider.zip](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-studio/22-Water-Divider.zip) |
| 23 | 雨水暗房 / Rain laboratory | 244.3 MB | [23-Rain-Laboratory.zip](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-studio/23-Rain-Laboratory.zip) |
| 24 | 十五个音 / Fifteen notes | 42.1 MB | [24-Fifteen-Notes.zip](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-studio/24-Fifteen-Notes.zip) |
| 25 | 六座摄影棚 / Six sets | 320.1 MB | [25-Six-Sets.zip](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-studio/25-Six-Sets.zip) |
| 26 | 全片剪辑台 / Film edit | 219.7 MB | [26-Editing-Table.zip](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-studio/26-Editing-Table.zip) |
| 27 | 制作源代码 / Production source | 2.9 MB | [27-Studio-Sources.zip](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-studio/27-Studio-Sources.zip) |
| 28 | 制作数据及字幕 / Data and captions | 0.3 MB | [28-Production-Data.zip](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-studio/28-Production-Data.zip) |
| 29 | 巡水人、船首与扬尘 / Waterkeeper & motion studies | 371.2 MB | [29-Motion-Studies.zip](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-studio/29-Motion-Studies.zip) |

## [4K 与连映 / 4K & programme](https://github.com/jdciencnk24/where-the-water-leads/releases/tag/v1.0.0-screen)

| 编号 | 内容 | 下载量 | 文件 |
| :--- | :--- | ---: | :--- |
| 31 | 正片 · 4K / Film 4K | 3.818 GB | [19 卷](#part-31) |
| 32 | 正片 · 4K 10 位可选字幕 / Film 4K 10-bit, selectable subtitles | 3.189 GB | [16 卷](#part-32) |
| 33 | 三片连映 · 高清 / Three films in HD | 3.152 GB | [16 卷](#part-33) |

<a id="part-31"></a>

### 31 · 31-Film-4K.zip

合并后的 ZIP 共 3,818,128,187 字节，SHA-256 为 `b86d3df0ccb585732e9c2d9c7e4f5fe1e503d7bf38bb2d8b9a60ed0f2c667b8b`。

[001](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/31-Film-4K.zip.001) · [002](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/31-Film-4K.zip.002) · [003](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/31-Film-4K.zip.003) · [004](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/31-Film-4K.zip.004) · [005](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/31-Film-4K.zip.005) · [006](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/31-Film-4K.zip.006) · [007](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/31-Film-4K.zip.007) · [008](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/31-Film-4K.zip.008) · [009](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/31-Film-4K.zip.009) · [010](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/31-Film-4K.zip.010)

[011](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/31-Film-4K.zip.011) · [012](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/31-Film-4K.zip.012) · [013](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/31-Film-4K.zip.013) · [014](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/31-Film-4K.zip.014) · [015](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/31-Film-4K.zip.015) · [016](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/31-Film-4K.zip.016) · [017](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/31-Film-4K.zip.017) · [018](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/31-Film-4K.zip.018) · [019](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/31-Film-4K.zip.019)

<a id="part-32"></a>

### 32 · 32-Film-10bit.zip

合并后的 ZIP 共 3,188,980,658 字节，SHA-256 为 `7fc2c6b9d44839a6b65b64d6e417af1eee8b2f811a9d5e35a841ba28f25bb72b`。

[001](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/32-Film-10bit.zip.001) · [002](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/32-Film-10bit.zip.002) · [003](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/32-Film-10bit.zip.003) · [004](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/32-Film-10bit.zip.004) · [005](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/32-Film-10bit.zip.005) · [006](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/32-Film-10bit.zip.006) · [007](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/32-Film-10bit.zip.007) · [008](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/32-Film-10bit.zip.008) · [009](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/32-Film-10bit.zip.009) · [010](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/32-Film-10bit.zip.010)

[011](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/32-Film-10bit.zip.011) · [012](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/32-Film-10bit.zip.012) · [013](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/32-Film-10bit.zip.013) · [014](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/32-Film-10bit.zip.014) · [015](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/32-Film-10bit.zip.015) · [016](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/32-Film-10bit.zip.016)

<a id="part-33"></a>

### 33 · 33-Three-Films-HD.zip

合并后的 ZIP 共 3,151,724,933 字节，SHA-256 为 `55276c2f353c6fcc9bf1ab8d9d996265d4dc6d6a379dd3ec5b32839f14964676`。

[001](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/33-Three-Films-HD.zip.001) · [002](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/33-Three-Films-HD.zip.002) · [003](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/33-Three-Films-HD.zip.003) · [004](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/33-Three-Films-HD.zip.004) · [005](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/33-Three-Films-HD.zip.005) · [006](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/33-Three-Films-HD.zip.006) · [007](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/33-Three-Films-HD.zip.007) · [008](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/33-Three-Films-HD.zip.008) · [009](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/33-Three-Films-HD.zip.009) · [010](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/33-Three-Films-HD.zip.010)

[011](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/33-Three-Films-HD.zip.011) · [012](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/33-Three-Films-HD.zip.012) · [013](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/33-Three-Films-HD.zip.013) · [014](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/33-Three-Films-HD.zip.014) · [015](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/33-Three-Films-HD.zip.015) · [016](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-screen/33-Three-Films-HD.zip.016)

## [院线放映 / Cinema](https://github.com/jdciencnk24/where-the-water-leads/releases/tag/v1.0.0-cinema)

| 编号 | 内容 | 下载量 | 文件 |
| :--- | :--- | ---: | :--- |
| 41 | 正片 · 4K 数字影院放映包 / 4K Scope DCP 5.1 | 15.998 GB | [80 卷](#part-41) |

<a id="part-41"></a>

### 41 · 41-4K-Cinema-DCP.zip

合并后的 ZIP 共 15,998,415,176 字节，SHA-256 为 `b84318e7a4731a419238fe0f948c3a62a14327e55a1204d93cda9ac99817e16a`。

[001](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.001) · [002](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.002) · [003](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.003) · [004](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.004) · [005](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.005) · [006](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.006) · [007](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.007) · [008](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.008) · [009](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.009) · [010](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.010)

[011](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.011) · [012](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.012) · [013](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.013) · [014](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.014) · [015](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.015) · [016](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.016) · [017](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.017) · [018](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.018) · [019](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.019) · [020](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.020)

[021](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.021) · [022](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.022) · [023](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.023) · [024](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.024) · [025](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.025) · [026](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.026) · [027](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.027) · [028](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.028) · [029](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.029) · [030](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.030)

[031](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.031) · [032](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.032) · [033](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.033) · [034](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.034) · [035](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.035) · [036](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.036) · [037](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.037) · [038](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.038) · [039](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.039) · [040](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.040)

[041](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.041) · [042](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.042) · [043](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.043) · [044](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.044) · [045](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.045) · [046](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.046) · [047](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.047) · [048](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.048) · [049](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.049) · [050](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.050)

[051](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.051) · [052](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.052) · [053](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.053) · [054](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.054) · [055](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.055) · [056](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.056) · [057](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.057) · [058](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.058) · [059](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.059) · [060](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.060)

[061](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.061) · [062](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.062) · [063](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.063) · [064](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.064) · [065](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.065) · [066](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.066) · [067](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.067) · [068](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.068) · [069](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.069) · [070](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.070)

[071](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.071) · [072](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.072) · [073](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.073) · [074](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.074) · [075](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.075) · [076](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.076) · [077](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.077) · [078](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.078) · [079](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.079) · [080](https://github.com/jdciencnk24/where-the-water-leads/releases/download/v1.0.0-cinema/41-4K-Cinema-DCP.zip.080)


[回到片页](README.md)　·　[来源、改编范围与许可](CREDITS.md)
