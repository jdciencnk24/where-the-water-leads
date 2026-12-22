#!/usr/bin/env python3
"""循水而行 · Where the Water Leads
Personal download and offline restoration for the public GitHub edition.
Python 3.9+, standard library. This utility never needs a GitHub account.
Run with no arguments to list editions. No option downloads everything by default.
"""
import argparse
import bisect
import hashlib
import http.client
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile

for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, 'reconfigure'):
        if stream.isatty():
            stream.reconfigure(errors='backslashreplace')
        else:
            stream.reconfigure(encoding='utf-8', errors='backslashreplace')

PROJECT = 'https://github.com/jdciencnk24/where-the-water-leads'
MIRRORS = {'27-Studio-Sources.zip', '28-Production-Data.zip'}
CHUNK = 2 * 1024 * 1024
# Shipment catalogue. Only these paths and exact sizes and SHA-256 values are accepted.
CATALOGUE = json.loads(r'''{
  "01": {
    "title": "正片 · 随身耳机版 / Film for headphones",
    "tag": "v1.0.0",
    "format": "file",
    "assets": [
      {
        "name": "01-Film-Headphones.mp4",
        "bytes": 99914605,
        "sha256": "557b1d4f2f20ea857fca40a5b7e42127a2d0da45899c32c18ad9cdfc73b702df"
      }
    ],
    "members": [
      {
        "path": "outputs/循水而行·地理学简史（随身耳机版）.mp4",
        "bytes": 99914605,
        "sha256": "557b1d4f2f20ea857fca40a5b7e42127a2d0da45899c32c18ad9cdfc73b702df"
      }
    ]
  },
  "02": {
    "title": "正片 · 高清双音轨 / HD, two mixes",
    "tag": "v1.0.0",
    "format": "file",
    "assets": [
      {
        "name": "02-Film-HD.mp4",
        "bytes": 841665074,
        "sha256": "a8907048476c51b14d72ab85454e8d19a1c879525ad9f4f2b93a36637681e486"
      }
    ],
    "members": [
      {
        "path": "outputs/循水而行·地理学简史（高清双音轨）.mp4",
        "bytes": 841665074,
        "sha256": "a8907048476c51b14d72ab85454e8d19a1c879525ad9f4f2b93a36637681e486"
      }
    ]
  },
  "03": {
    "title": "四十二瓶雨 / Forty-Two Bottles of Rain",
    "tag": "v1.0.0",
    "format": "file",
    "assets": [
      {
        "name": "03-Forty-Two-Bottles.mp4",
        "bytes": 1134302885,
        "sha256": "1412f7c05c36bfee3c751e63355dff957d54427a81013eabd7a5e97fdea91a2c"
      }
    ],
    "members": [
      {
        "path": "outputs/循水而行·四十二瓶雨.mp4",
        "bytes": 1134302885,
        "sha256": "1412f7c05c36bfee3c751e63355dff957d54427a81013eabd7a5e97fdea91a2c"
      }
    ]
  },
  "04": {
    "title": "星期六的雨 / Saturday Rain",
    "tag": "v1.0.0",
    "format": "file",
    "assets": [
      {
        "name": "04-Saturday-Rain.mp4",
        "bytes": 645748426,
        "sha256": "80eae9456708d07535d3e6113750d3abc4a92567a11850f49c99351e581f64e9"
      }
    ],
    "members": [
      {
        "path": "outputs/循水而行·星期六的雨.mp4",
        "bytes": 645748426,
        "sha256": "80eae9456708d07535d3e6113750d3abc4a92567a11850f49c99351e581f64e9"
      }
    ]
  },
  "05": {
    "title": "一只手的尺度 · 影像手记 / Behind the scenes",
    "tag": "v1.0.0",
    "format": "file",
    "assets": [
      {
        "name": "05-Behind-The-Scenes.mp4",
        "bytes": 298123942,
        "sha256": "39c14838da1661702c04f51cb3d786a88dd7e70c08f643cf679147bdf29cb52c"
      }
    ],
    "members": [
      {
        "path": "outputs/循水而行·影像手记.mp4",
        "bytes": 298123942,
        "sha256": "39c14838da1661702c04f51cb3d786a88dd7e70c08f643cf679147bdf29cb52c"
      }
    ]
  },
  "06": {
    "title": "电车开走以后 / After the Tram",
    "tag": "v1.0.0",
    "format": "file",
    "assets": [
      {
        "name": "06-After-The-Tram.mp4",
        "bytes": 280437954,
        "sha256": "1660dbc694686dab5b00797088b36022ed5214320f800c684d2f1ea82becd41c"
      }
    ],
    "members": [
      {
        "path": "outputs/循水而行·电车开走以后.mp4",
        "bytes": 280437954,
        "sha256": "1660dbc694686dab5b00797088b36022ed5214320f800c684d2f1ea82becd41c"
      }
    ]
  },
  "07": {
    "title": "先导片 · 放映版 / Trailer",
    "tag": "v1.0.0",
    "format": "file",
    "assets": [
      {
        "name": "07-Trailer.mp4",
        "bytes": 106440368,
        "sha256": "25285c0a50e60fd8bb2c3a5620907bd0b80ba7fba66618285111d14a60b0c26f"
      }
    ],
    "members": [
      {
        "path": "outputs/循水而行·先导片.mp4",
        "bytes": 106440368,
        "sha256": "25285c0a50e60fd8bb2c3a5620907bd0b80ba7fba66618285111d14a60b0c26f"
      }
    ]
  },
  "08": {
    "title": "耳机连映 / Programme audio",
    "tag": "v1.0.0",
    "format": "file",
    "assets": [
      {
        "name": "08-Programme-Audio.m4a",
        "bytes": 40138307,
        "sha256": "4524f4a5dc9f52ccb0434f7c6663c5cf1051f959bb142d8cbcd95253ece30542"
      }
    ],
    "members": [
      {
        "path": "outputs/循水而行·耳机连映.m4a",
        "bytes": 40138307,
        "sha256": "4524f4a5dc9f52ccb0434f7c6663c5cf1051f959bb142d8cbcd95253ece30542"
      }
    ]
  },
  "09": {
    "title": "电影原声 / Original music",
    "tag": "v1.0.0",
    "format": "file",
    "assets": [
      {
        "name": "09-Original-Music.flac",
        "bytes": 78709887,
        "sha256": "370b983836a96d70c2fa5804a99820e346220b89180d4bfeba558a90860e0bb8"
      }
    ],
    "members": [
      {
        "path": "outputs/循水而行·电影原声.flac",
        "bytes": 78709887,
        "sha256": "370b983836a96d70c2fa5804a99820e346220b89180d4bfeba558a90860e0bb8"
      }
    ]
  },
  "10": {
    "title": "放映厅、海报、索引、镜头表和中英字幕 / Screening room & extras",
    "tag": "v1.0.0",
    "format": "zip",
    "members": [
      {
        "path": "工程索引.md",
        "bytes": 22187,
        "sha256": "3a06eb072f3ad3b65da01702c3796791e1c58a0402da7c33b17680c42d0f7f60"
      },
      {
        "path": "镜头表.csv",
        "bytes": 53201,
        "sha256": "2dcc6da45cf3375a638b25ec61dd1a51386891a1be21dcb3e8ad1103bc11fbbe"
      },
      {
        "path": "放映厅.html",
        "bytes": 1141325,
        "sha256": "2ebc5801855a8321ccdd05e18b8ded237a7da56a2091ba644ea5f43e9f3b6ef2"
      },
      {
        "path": "outputs/循水而行·海报.jpg",
        "bytes": 5042366,
        "sha256": "f43b0ae87f11d02aa400263addee1964ea06a130b50e7d3756347297bcd73bba"
      },
      {
        "path": "outputs/循水而行·中文字幕.srt",
        "bytes": 12246,
        "sha256": "9ee613c2794253df423bc61090415c5352f2126d53b51583378ef04ea2d5a5db"
      },
      {
        "path": "outputs/循水而行·英文字幕.srt",
        "bytes": 12824,
        "sha256": "2251d3e7634fca225ec6923c26300e9ef4c8cf4fbd4a0359472c7970084bd4e6"
      },
      {
        "path": "SHA256SUMS.txt",
        "bytes": 2888,
        "sha256": "54f64c3fcca1424a0f1306fd377050bafa44ad10f0557eeb882dde09def81da9"
      }
    ],
    "assets": [
      {
        "name": "10-Screening-Room.zip",
        "bytes": 5914866,
        "sha256": "4b8bb6205c06038dee8a4f51ad8a46763eac2a9e8304e96dd8d4cf6fe74c5e1b"
      }
    ]
  },
  "11": {
    "title": "观影手册、随片手记 / Two interactive guides",
    "tag": "v1.0.0",
    "format": "zip",
    "members": [
      {
        "path": "outputs/循水而行·观影手册.html",
        "bytes": 134900920,
        "sha256": "81a567131c1669ddea155288130e604e8de401838a4efa950b0a8b3e02b06856"
      },
      {
        "path": "outputs/循水而行·四十二瓶雨随片手记.html",
        "bytes": 63629464,
        "sha256": "63922c29c9bbbe1443917346f563909b94d4da021be2749d32709e19a91c57c9"
      }
    ],
    "assets": [
      {
        "name": "11-Guides.zip",
        "bytes": 147548640,
        "sha256": "f848364c585b986c84eca37afc1ea1ef9c7030f265360aa61ea3678c8b261b40"
      }
    ]
  },
  "21": {
    "title": "湖岸三机位 / Lakeshore cameras",
    "tag": "v1.0.0-studio",
    "format": "zip",
    "members": [
      {
        "path": "outputs/循水而行·湖岸三机位.blend",
        "bytes": 413797947,
        "sha256": "0a8f59c038b147b00682e171febc837260d7e41971aa8f3172a39d9ab33c875c"
      }
    ],
    "assets": [
      {
        "name": "21-Lakeshore.zip",
        "bytes": 413798131,
        "sha256": "aa0ac92c003224955c785b9c663d7047824429d8837c584dd9cd8cad33870ff7"
      }
    ]
  },
  "22": {
    "title": "一指之间 / Water divider",
    "tag": "v1.0.0-studio",
    "format": "zip",
    "members": [
      {
        "path": "outputs/循水而行·一指之间.blend",
        "bytes": 315342858,
        "sha256": "bbf8cbdc845e015c08fe896cd5cad55eba3d7d77759c56e0bd906069b3b3447d"
      }
    ],
    "assets": [
      {
        "name": "22-Water-Divider.zip",
        "bytes": 315343036,
        "sha256": "31dea21318f333329eda9d41069f942f3bcd28de4c4f2e150786c00619ee17f4"
      }
    ]
  },
  "23": {
    "title": "雨水暗房 / Rain laboratory",
    "tag": "v1.0.0-studio",
    "format": "zip",
    "members": [
      {
        "path": "outputs/循水而行·雨水暗房.blend",
        "bytes": 244336232,
        "sha256": "c3f5a4fa395b56405d86d1d15b48627fdbfe1d6eb4260d70a37b14d24d2d1724"
      }
    ],
    "assets": [
      {
        "name": "23-Rain-Laboratory.zip",
        "bytes": 244336410,
        "sha256": "30d4dea2d01390614874af93af0de53311ad1d9a30a861d95f1f9f0d5bfbd055"
      }
    ]
  },
  "24": {
    "title": "十五个音 / Fifteen notes",
    "tag": "v1.0.0-studio",
    "format": "zip",
    "members": [
      {
        "path": "outputs/循水而行·十五个音.blend",
        "bytes": 42145383,
        "sha256": "69e82b8f1aaaabb0a5244a9d6665ee2e22e15cbf3f999c3085ba3e0d6b45bad9"
      }
    ],
    "assets": [
      {
        "name": "24-Fifteen-Notes.zip",
        "bytes": 42145561,
        "sha256": "a231c78592a5edea0e769628a1726bde826126c195eb308aa886538d37fb8660"
      }
    ]
  },
  "25": {
    "title": "六座摄影棚 / Six sets",
    "tag": "v1.0.0-studio",
    "format": "zip",
    "members": [
      {
        "path": "outputs/循水而行·六座摄影棚.blend",
        "bytes": 320131827,
        "sha256": "744976c0bfe1161fb35a15722562318b6514fb88411dba47ce171727dd2b092d"
      }
    ],
    "assets": [
      {
        "name": "25-Six-Sets.zip",
        "bytes": 320132011,
        "sha256": "5e83e0f1c6c026545eb6ffb0ada0e8f217a94bf6aef11bdf1934056609cccf9e"
      }
    ]
  },
  "26": {
    "title": "全片剪辑台 / Film edit",
    "tag": "v1.0.0-studio",
    "format": "zip",
    "members": [
      {
        "path": "outputs/循水而行·全片剪辑台.blend",
        "bytes": 219653763,
        "sha256": "882ecc288ad8bc0f1ea6f4c2a04646eca3c8cb4d32dbcaab699c7e6a6f03a75f"
      }
    ],
    "assets": [
      {
        "name": "26-Editing-Table.zip",
        "bytes": 219653947,
        "sha256": "7760e21c1126828f8d91d02101a86004aff2e36c07ad647635a278034e2a4a5d"
      }
    ]
  },
  "27": {
    "title": "制作源代码 / Production source",
    "tag": "v1.0.0-studio",
    "format": "file",
    "assets": [
      {
        "name": "27-Studio-Sources.zip",
        "bytes": 2867185,
        "sha256": "e855bb647753db8953e25b409d85f5199e5e919b7a3ea84f5166992386cfe864"
      }
    ],
    "members": [
      {
        "path": "production/27-Studio-Sources.zip",
        "bytes": 2867185,
        "sha256": "e855bb647753db8953e25b409d85f5199e5e919b7a3ea84f5166992386cfe864"
      }
    ]
  },
  "28": {
    "title": "制作数据及字幕 / Data and captions",
    "tag": "v1.0.0-studio",
    "format": "file",
    "assets": [
      {
        "name": "28-Production-Data.zip",
        "bytes": 327769,
        "sha256": "5a363bc61b8323860ea62efbf90c7f8757af327cd3698b52be9b113c58e97ba4"
      }
    ],
    "members": [
      {
        "path": "production/28-Production-Data.zip",
        "bytes": 327769,
        "sha256": "5a363bc61b8323860ea62efbf90c7f8757af327cd3698b52be9b113c58e97ba4"
      }
    ]
  },
  "29": {
    "title": "巡水人、船首与扬尘 / Waterkeeper & motion studies",
    "tag": "v1.0.0-studio",
    "format": "file",
    "assets": [
      {
        "name": "29-Motion-Studies.zip",
        "bytes": 371158992,
        "sha256": "ce94614ec64b757a5681cb9df75dc6909e2c00f52a4b0e39ea9e58a77248e1ce"
      }
    ],
    "members": [
      {
        "path": "production/29-Motion-Studies.zip",
        "bytes": 371158992,
        "sha256": "ce94614ec64b757a5681cb9df75dc6909e2c00f52a4b0e39ea9e58a77248e1ce"
      }
    ]
  },
  "31": {
    "title": "正片 · 4K / Film 4K",
    "tag": "v1.0.0-screen",
    "format": "split-zip",
    "members": [
      {
        "path": "outputs/循水而行·地理学简史（4K）.mp4",
        "bytes": 3818127851,
        "sha256": "8ec43f364e7476a71e69ee5bb2ec642c11ca89739477e052a469ba4e5a5627c6"
      }
    ],
    "assets": [
      {
        "name": "31-Film-4K.zip.001",
        "bytes": 201326592,
        "sha256": "2eea0b16d9b2e757ae890e633cb7d201357e7f23cfa0fe256bb664e365c664bd"
      },
      {
        "name": "31-Film-4K.zip.002",
        "bytes": 201326592,
        "sha256": "3be225377d2c630f43f61f960d546d9bd2ce9bba5cacfb568c26fd064c347446"
      },
      {
        "name": "31-Film-4K.zip.003",
        "bytes": 201326592,
        "sha256": "918dbd9cfb5c02c718c755ae80004a1baea690f410219a7fbbd9f362445d0897"
      },
      {
        "name": "31-Film-4K.zip.004",
        "bytes": 201326592,
        "sha256": "16929886bd9c6b9ee0f53d92e96f025320191fe9b1fe261f2bd80849599b2786"
      },
      {
        "name": "31-Film-4K.zip.005",
        "bytes": 201326592,
        "sha256": "eb9aafda72a2e78f328f02416d678e69b14bb61dbd1b5183085190e9ea487b53"
      },
      {
        "name": "31-Film-4K.zip.006",
        "bytes": 201326592,
        "sha256": "a5df4a6a4085c8ef3e7f32fd2564111ab08a0a18ef362ae27a5cfc161b7b7aa2"
      },
      {
        "name": "31-Film-4K.zip.007",
        "bytes": 201326592,
        "sha256": "f45f3de4350837d0674c3bccb8be455eccf4addd171f96386132d41b90777485"
      },
      {
        "name": "31-Film-4K.zip.008",
        "bytes": 201326592,
        "sha256": "c9ab1ffdfb70f7f38e434149c5a9a0f3261996524998afd6eb14bb44c5329d19"
      },
      {
        "name": "31-Film-4K.zip.009",
        "bytes": 201326592,
        "sha256": "94234848b1ff727ec521802ddc5a4442ac9f39cf1c4ce9ec69ee0515d1809449"
      },
      {
        "name": "31-Film-4K.zip.010",
        "bytes": 201326592,
        "sha256": "a19ba09df7cdb3b41c23cbb6030e6f9cde4481e8fd62c1cbc43f6b1736a91f14"
      },
      {
        "name": "31-Film-4K.zip.011",
        "bytes": 201326592,
        "sha256": "dba197184cd51a84b915076c11a4595068c3a2bc5e4d3855b373a6a042ac2e3a"
      },
      {
        "name": "31-Film-4K.zip.012",
        "bytes": 201326592,
        "sha256": "0483d7a271d75f5c85c3641533aedb2488c9fa4ce9c439d1e8ab2c766f3bc897"
      },
      {
        "name": "31-Film-4K.zip.013",
        "bytes": 201326592,
        "sha256": "03448ad88550f3ab1c4aeee24c89cc62b5c997b05051595d13ecf4264852c44f"
      },
      {
        "name": "31-Film-4K.zip.014",
        "bytes": 201326592,
        "sha256": "0623b3877be5b6366e5a4fef0c55ee67af02a7e96a5a07bb2d6c859ff347b046"
      },
      {
        "name": "31-Film-4K.zip.015",
        "bytes": 201326592,
        "sha256": "6848a1a91ec276bb44a1f2443b24e2e6f66fa2e98072a0d4efd0d6f0c11fdd7f"
      },
      {
        "name": "31-Film-4K.zip.016",
        "bytes": 201326592,
        "sha256": "753eac54cad40c4a635c8630afdeb8ca76a939f8c1ce01243d4211432acab886"
      },
      {
        "name": "31-Film-4K.zip.017",
        "bytes": 201326592,
        "sha256": "da134b6d4b5ddf8499b7aa242fb9aa83a372866c0fc8824fe44d247dc4cde412"
      },
      {
        "name": "31-Film-4K.zip.018",
        "bytes": 201326592,
        "sha256": "473450bf4cf482513b17447d0ed619eabd2a6d7c9ce90b916474e4923a7fce42"
      },
      {
        "name": "31-Film-4K.zip.019",
        "bytes": 194249531,
        "sha256": "9f919e2fb8a793d8448510e72d2afd7499284c42af412c197a6f5fbbdc35890d"
      }
    ],
    "archive": "31-Film-4K.zip",
    "archive_sha256": "b86d3df0ccb585732e9c2d9c7e4f5fe1e503d7bf38bb2d8b9a60ed0f2c667b8b",
    "length": 3818128187
  },
  "32": {
    "title": "正片 · 4K 10 位可选字幕 / Film 4K 10-bit, selectable subtitles",
    "tag": "v1.0.0-screen",
    "format": "split-zip",
    "members": [
      {
        "path": "outputs/循水而行·地理学简史（4K 10位可选字幕）.mp4",
        "bytes": 3188980286,
        "sha256": "0e294e2c42b7c1645ce415484a8886b7ce9c7df05877bbfd2e0fc481ced55df5"
      }
    ],
    "assets": [
      {
        "name": "32-Film-10bit.zip.001",
        "bytes": 201326592,
        "sha256": "54f432f5e2bed140b82a90a31590bbdb5988ddbeb2303404a01a1e9312002254"
      },
      {
        "name": "32-Film-10bit.zip.002",
        "bytes": 201326592,
        "sha256": "5f48c2d4f4b3c2ab30adccb5a08ddbc97cc8d9c01596898dd3a41b111cee4faa"
      },
      {
        "name": "32-Film-10bit.zip.003",
        "bytes": 201326592,
        "sha256": "518c8aae076737bd2d324f6f6891befcfa35cc10a2c58403fbd4ada916d9c032"
      },
      {
        "name": "32-Film-10bit.zip.004",
        "bytes": 201326592,
        "sha256": "8a445bc4bd35a1ef73566b2f791f9143a732a0fddab529e4e1e1e1f9dccf5a47"
      },
      {
        "name": "32-Film-10bit.zip.005",
        "bytes": 201326592,
        "sha256": "ef1965f9c9a65d516814607c7feb4af1521d091e4955cb31d227062211b329e3"
      },
      {
        "name": "32-Film-10bit.zip.006",
        "bytes": 201326592,
        "sha256": "fc133a4ff5f0f64815ac8d2a12dee0580054e70f546d112d338cbf8f6c7c8fbb"
      },
      {
        "name": "32-Film-10bit.zip.007",
        "bytes": 201326592,
        "sha256": "21e74f7085d34ab045ea957372bdcfa9831e6a584fae306986ebcfaadb70c317"
      },
      {
        "name": "32-Film-10bit.zip.008",
        "bytes": 201326592,
        "sha256": "f4d3ebce0f3f63f217955f67dfaeeab577bc353f8fc2611a41357e0ee8e34e46"
      },
      {
        "name": "32-Film-10bit.zip.009",
        "bytes": 201326592,
        "sha256": "7608e0a79405a23d3af16f9da8ebec74b4de68cf3ee90ce0b234f7416d5e424e"
      },
      {
        "name": "32-Film-10bit.zip.010",
        "bytes": 201326592,
        "sha256": "f588a25dc5bf0aee2e86d95e36c6856fe92b5f7469348ac1736ac616b37aee25"
      },
      {
        "name": "32-Film-10bit.zip.011",
        "bytes": 201326592,
        "sha256": "167932588e0eb707a6a5a1e1935fc451804faa0313db9b67bb6d018ecbcf6a16"
      },
      {
        "name": "32-Film-10bit.zip.012",
        "bytes": 201326592,
        "sha256": "081117c22cac2d6a8caa2776f2b9edb92f88b682805bd38524c333f39dea0ffb"
      },
      {
        "name": "32-Film-10bit.zip.013",
        "bytes": 201326592,
        "sha256": "a4b221468974d0e726bcdc8a0fb40b16296bb7c1359d2ca2591ff0cc613d8104"
      },
      {
        "name": "32-Film-10bit.zip.014",
        "bytes": 201326592,
        "sha256": "89fa8b7cea551723add04807302e7116a363d068c5c59ae1c3782af2e04170c4"
      },
      {
        "name": "32-Film-10bit.zip.015",
        "bytes": 201326592,
        "sha256": "2a93f4d1c64e422b90d816a6b4e06874c775efd850073c1551d9ef262acbfa80"
      },
      {
        "name": "32-Film-10bit.zip.016",
        "bytes": 169081778,
        "sha256": "de9491cf23e3a0ea43863af13189ad9b7b16ebd21581a3fdc9bcf3986f0bf4c6"
      }
    ],
    "archive": "32-Film-10bit.zip",
    "archive_sha256": "7fc2c6b9d44839a6b65b64d6e417af1eee8b2f811a9d5e35a841ba28f25bb72b",
    "length": 3188980658
  },
  "33": {
    "title": "三片连映 · 高清 / Three films in HD",
    "tag": "v1.0.0-screen",
    "format": "split-zip",
    "members": [
      {
        "path": "outputs/循水而行·三片连映（高清）.mp4",
        "bytes": 3151724595,
        "sha256": "b907894276b8d904011966c7256238e0a43906b63329f00e4f4bdf26dc756cd4"
      }
    ],
    "assets": [
      {
        "name": "33-Three-Films-HD.zip.001",
        "bytes": 201326592,
        "sha256": "e264579f9b4f9ddbfd647c6def0080f1246a3d3037148583bd9d9e8c5225c90f"
      },
      {
        "name": "33-Three-Films-HD.zip.002",
        "bytes": 201326592,
        "sha256": "2fd1a3d6ebd7a65211b1c2a7aa6140cb852cd2a3d5973d9ea217e0cc96c66f1e"
      },
      {
        "name": "33-Three-Films-HD.zip.003",
        "bytes": 201326592,
        "sha256": "b8ab5f82e577d05f0e9c5c2b56eaa843b884b17bece70bf65314ed2260e939b8"
      },
      {
        "name": "33-Three-Films-HD.zip.004",
        "bytes": 201326592,
        "sha256": "0dfa95edc16d553d68f426d9ca04088365b9fe1dcadc7f9be40a1bb3b76dab5b"
      },
      {
        "name": "33-Three-Films-HD.zip.005",
        "bytes": 201326592,
        "sha256": "584e1f04b2dc0425a80d17562da315c4da43b3b8f82598bba43e632bad253376"
      },
      {
        "name": "33-Three-Films-HD.zip.006",
        "bytes": 201326592,
        "sha256": "7289a809d2edd028faf1ba47a4f4909c1f8a0ca612130265955181f988e7c94f"
      },
      {
        "name": "33-Three-Films-HD.zip.007",
        "bytes": 201326592,
        "sha256": "3a03cb152889cea395de0a66d79f140cd9a6badd35b401903a884c655d6305cd"
      },
      {
        "name": "33-Three-Films-HD.zip.008",
        "bytes": 201326592,
        "sha256": "f1064e0f3720d27e8c70e516de00f85690227a83f7a7004888d8cee163d29ccc"
      },
      {
        "name": "33-Three-Films-HD.zip.009",
        "bytes": 201326592,
        "sha256": "a5af5127484cd226f2b8e6e77d95dbbe7313eab258415caf0196fc40b16443c0"
      },
      {
        "name": "33-Three-Films-HD.zip.010",
        "bytes": 201326592,
        "sha256": "8312d6a329a17af2b0cd67907a014fe3e061d2e9b711b1c4c5fdd239eed95497"
      },
      {
        "name": "33-Three-Films-HD.zip.011",
        "bytes": 201326592,
        "sha256": "bcd16523ea8cccd62b8509533c04b3ebc3cf15f47c93e4f0bbce6820e0ce6261"
      },
      {
        "name": "33-Three-Films-HD.zip.012",
        "bytes": 201326592,
        "sha256": "08fc0c0473cf12010715dc51e4cc058cb2931298bc894f99a84173445faabda0"
      },
      {
        "name": "33-Three-Films-HD.zip.013",
        "bytes": 201326592,
        "sha256": "3ecf09f02ddf983b72bc8b085fda94abad916ead6c29ff22de51f295f1fbada0"
      },
      {
        "name": "33-Three-Films-HD.zip.014",
        "bytes": 201326592,
        "sha256": "27312cc33b977c235558eb9fbae49382152ce26b1239540ff1a604ebfd9488bd"
      },
      {
        "name": "33-Three-Films-HD.zip.015",
        "bytes": 201326592,
        "sha256": "d3cc7f69738cca58e8394b8c03c55f4bbc0ecd755764f6ec4f0fbcb27de13256"
      },
      {
        "name": "33-Three-Films-HD.zip.016",
        "bytes": 131826053,
        "sha256": "4a2fd2215f6a00907c802f28f3621b10cb804b79de9e6f0505617d9f6ddd2452"
      }
    ],
    "archive": "33-Three-Films-HD.zip",
    "archive_sha256": "55276c2f353c6fcc9bf1ab8d9d996265d4dc6d6a379dd3ec5b32839f14964676",
    "length": 3151724933
  },
  "41": {
    "title": "正片 · 4K 数字影院放映包 / 4K Scope DCP 5.1",
    "tag": "v1.0.0-cinema",
    "format": "split-zip",
    "members": [
      {
        "path": "Cinema/SHA256SUMS.txt",
        "bytes": 1008,
        "sha256": "6aab1e651bf79c5f3efc405f542873eece72da49ad9091874ca2f47522a13019"
      },
      {
        "path": "Cinema/XunShuiErXing_SHR-1_S_CMN-qms_51_4K_20261220_SMPTE_OV/ASSETMAP.xml",
        "bytes": 1822,
        "sha256": "40a5b208e46804cf31b964dec4712a6f0d6e049426cc4c71fcfb4a43dc8eca51"
      },
      {
        "path": "Cinema/XunShuiErXing_SHR-1_S_CMN-qms_51_4K_20261220_SMPTE_OV/cpl_47670829-9bad-419e-8084-37f562e6ecf1.xml",
        "bytes": 16341,
        "sha256": "f51d7e6b3adfd8bd1276bbc37bd6d47a2482fab1cd4cf922e142748e0455f836"
      },
      {
        "path": "Cinema/XunShuiErXing_SHR-1_S_CMN-qms_51_4K_20261220_SMPTE_OV/j2c_bbbf395b-e807-429c-8372-3e692e45a8fd.mxf",
        "bytes": 15315087814,
        "sha256": "09da8386ddd7499a445d3b4d335bd910f333441731b11d82154bee35081299ea"
      },
      {
        "path": "Cinema/XunShuiErXing_SHR-1_S_CMN-qms_51_4K_20261220_SMPTE_OV/pcm_04a29003-a1a3-4174-a3d3-4c973d0ffde3.mxf",
        "bytes": 683293426,
        "sha256": "a2361df373dd9aefc171258565758b6c2161932cdb39d262445bdb718807c245"
      },
      {
        "path": "Cinema/XunShuiErXing_SHR-1_S_CMN-qms_51_4K_20261220_SMPTE_OV/pkl_6ee0e25a-b17c-4dac-8f00-5cfcd3074276.xml",
        "bytes": 8944,
        "sha256": "a100f85fec70ec05763cf01ccfba350a16b19f36337d4dfefac4ed7b8f2fc81d"
      },
      {
        "path": "Cinema/XunShuiErXing_SHR-1_S_CMN-qms_51_4K_20261220_SMPTE_OV/VOLINDEX.xml",
        "bytes": 141,
        "sha256": "f4ea6ff90be03e180ecb1e06fd4472abcf04c02d46ae7f2bd1b73635e10f88e2"
      },
      {
        "path": "Cinema/放映说明.md",
        "bytes": 3532,
        "sha256": "3212ac0a7b2178125f4295f6ea009f85a6e8ad4232e4d239d9d23f2731e4f7bc"
      }
    ],
    "assets": [
      {
        "name": "41-4K-Cinema-DCP.zip.001",
        "bytes": 201326592,
        "sha256": "e73bf0680397703aca1999c1715a20c64e4b117e76319d50d09f701aad0669ee"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.002",
        "bytes": 201326592,
        "sha256": "691b71a29e3631b900ae1cf3413503e55ed1a6a4425ee9f03bc3dac84a24ff45"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.003",
        "bytes": 201326592,
        "sha256": "15dc0625df1cd7927305698b74cb0a533c08c6527ad7befacc0ac1116e0c48ba"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.004",
        "bytes": 201326592,
        "sha256": "874350c5bbe4ff225f69e3459e6fee96dbc36c87a38c1553de541d0c00457d97"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.005",
        "bytes": 201326592,
        "sha256": "a13da4dc8fb0ad8775c9e4eeb0b5bccf1ed64fb53c7bb9049d4e1a94b93d4e36"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.006",
        "bytes": 201326592,
        "sha256": "d334dd5b8703b4db9c2142e6d1bac2ba6a519f21a5a2a3910491c19d019a8a48"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.007",
        "bytes": 201326592,
        "sha256": "f5116a96eca71e1357e37139b544431ce76de692b2600d528d04a2ed48df229d"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.008",
        "bytes": 201326592,
        "sha256": "68b500ae271cb140c4be1acdea9a1e4faeaa7c1f7d98f03fb457f7aec4df5ebf"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.009",
        "bytes": 201326592,
        "sha256": "1d3c4841a93d273c5a548fa346d2a1eb92f849014e3a84dfb57ced742e5c2915"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.010",
        "bytes": 201326592,
        "sha256": "a3756b6ef99c600cbc8109a42bc8f3757b1b1c97891a0f7007674d6e8bcfedfe"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.011",
        "bytes": 201326592,
        "sha256": "0fecf0c4d0d19328bfbdc1466bacf4c6cfa30348524de9a63e906a91cc2ae0ea"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.012",
        "bytes": 201326592,
        "sha256": "cf1e99825e5ed52969758b7176c0599ef99a763b569183046e4ee21b8490834a"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.013",
        "bytes": 201326592,
        "sha256": "0dfec3284c89e355b03ea5a73d16741cf7e6aef906049727aaef1ed1ca3c7af9"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.014",
        "bytes": 201326592,
        "sha256": "f7de5556d8d5fdbd5284f940e7cd39b67562f92021c272a21a73e8e501313459"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.015",
        "bytes": 201326592,
        "sha256": "dc15b5629155c7b615fb4ee5545feea6a6dfdc056991a3a43f91472621a7b4e3"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.016",
        "bytes": 201326592,
        "sha256": "d0172e678b725b3081b94f43adcaf6f6dcdd09f0159979cb0b884ce62a07f98d"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.017",
        "bytes": 201326592,
        "sha256": "093f247c58c91da14767649800f9df98ac8cde69946550af28b68602ce7fb5ec"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.018",
        "bytes": 201326592,
        "sha256": "55b48ddb05786f1a400cd8730948a9002c30478a04bccbca94d585a79c0ef68b"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.019",
        "bytes": 201326592,
        "sha256": "98fd8ab5252b3a297f5dea4b0383d08e8d1f3d737e9cd2835c7697b0194a0677"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.020",
        "bytes": 201326592,
        "sha256": "c441b62fdb717cc59afb09c8b4932e03c05a07dcd47ab36a0ec630d58f4af49b"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.021",
        "bytes": 201326592,
        "sha256": "744b0b5de6e731cf1a71ea24a02c74316087e339941bec4eba9c9c866ec1d870"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.022",
        "bytes": 201326592,
        "sha256": "2db5be5fbed8698865912c82b3f05aeb37b1e50c3d04f6b0d174f923448b666f"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.023",
        "bytes": 201326592,
        "sha256": "85f6ceeb1d387b4d4dc5ccce75101068b3dc2f6134cc6408d13436c117b5ac04"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.024",
        "bytes": 201326592,
        "sha256": "d84fb9a39efb90037862ccb077dd7e879e35f356cd1fd6398d33e3bd5bdf7d55"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.025",
        "bytes": 201326592,
        "sha256": "103dd11c0bfd755870b02104f8d89a9bb563b6906cc9b3ff3c6bee2772186c87"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.026",
        "bytes": 201326592,
        "sha256": "c88cbaf8ac209865c87f1b7a478c77879ad6341b62fb5b83d6b8ba64d88bfe77"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.027",
        "bytes": 201326592,
        "sha256": "b166f09d49a2c6a0409bece6a33de43b5ce4b92db64d1dc5bda2d817668ef579"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.028",
        "bytes": 201326592,
        "sha256": "d59d9633f7f840250336c1cc75419de1e3d15b5cedeac4fadcd229184463fbb2"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.029",
        "bytes": 201326592,
        "sha256": "571d9393d0b2af165871a2b6356cb2e6c4b02c917fad731966137bf0d490bf24"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.030",
        "bytes": 201326592,
        "sha256": "36a5835bbe28f36fd9110c338062e60923e988006ebe1efaabb25c552faa403f"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.031",
        "bytes": 201326592,
        "sha256": "e4208c14a3b3a3cc9d8f708ee2750964bfe81f67ff663485dd6205b766f4d7d8"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.032",
        "bytes": 201326592,
        "sha256": "71953eeb0f15d75c1ec7974a7a3c32d44da1eb66762e439d3d0c947bc772f3cd"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.033",
        "bytes": 201326592,
        "sha256": "a7652d4a2af67fc3dca278ddb7f92581a65dc5dcf19dc41742fdf97950908962"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.034",
        "bytes": 201326592,
        "sha256": "9e267f5e814d9fc73ef35c2b2064726a6df0a7e8b836937a591b19463bcb27c8"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.035",
        "bytes": 201326592,
        "sha256": "2d9261dfd4940a3311a842087bc4a8eb7793c47507aec6eeb05f26952851619b"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.036",
        "bytes": 201326592,
        "sha256": "b99fc5b5d82351f3c086c7fa3586ad83ce2bd49eb9b02dcbc57200b223ddd1df"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.037",
        "bytes": 201326592,
        "sha256": "df2eeca679761f4780e38ad5cd25ac4f454d7cea961837d5835e78883b091960"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.038",
        "bytes": 201326592,
        "sha256": "8c68ddebb16c3e36abbaa7d5fff8e6562361d81387c265af61521b448e6dae5d"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.039",
        "bytes": 201326592,
        "sha256": "bfba1819d8eb68fc51b9c0fa902e811314ae3afca49f6d12b3be868e6eecb48a"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.040",
        "bytes": 201326592,
        "sha256": "d76dfa65c550f6357084a402949352f3f12056d261a88097073fbb4bf3e1ba1a"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.041",
        "bytes": 201326592,
        "sha256": "6b1624cdcee6cdb7de8a87a83d517f3289fd50dbbc5dc564d6b5624cc07309f3"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.042",
        "bytes": 201326592,
        "sha256": "f46bcbceb5e971366c7e6050995b0ba59fb37525ba26495f6f5ac5d17ffffc52"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.043",
        "bytes": 201326592,
        "sha256": "63d9a0f0b28b3686acac8bd4fd28dec0570178c9a6387319e2b46ea95c0ece77"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.044",
        "bytes": 201326592,
        "sha256": "f89754c0ba487b3ea3adbd0f698f852316aa7343bc051fcf1047b96fde0529db"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.045",
        "bytes": 201326592,
        "sha256": "ff7a276d97f2e736745c1102d5b0c31555970fed2eaf4a07a66455341f90f74d"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.046",
        "bytes": 201326592,
        "sha256": "00d196dd3b449b95a5987c20d5a66e007f416db9b3e0d9c14e6db84788e7b562"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.047",
        "bytes": 201326592,
        "sha256": "8e7bb880fb25c9294b95dbe250c1de824520a65c7857b330eea2df6599d40953"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.048",
        "bytes": 201326592,
        "sha256": "214ccb109f88175eacac53a9e40012f85e6b3d86f902b10f56b296c1657ddfa4"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.049",
        "bytes": 201326592,
        "sha256": "02b2b397e244ac32d5d85babc47218b5d170c64f616a847eec59e5f2e0f36199"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.050",
        "bytes": 201326592,
        "sha256": "496a8bff253dda814b92428d933b0d5df3f8b19f2153bb14b125db668973851e"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.051",
        "bytes": 201326592,
        "sha256": "1008802574070d2de998c29b32409978211ed0b35d2e3444d1ca1fc1bd4132cd"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.052",
        "bytes": 201326592,
        "sha256": "3f4fbfba51530cce8b82d8f5fcc660270e3d2e8f65055cd3b63ace3578594745"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.053",
        "bytes": 201326592,
        "sha256": "184bf140d33ac087d80bda9b360c0ce7c09453946604d1261bbebaac47dd1578"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.054",
        "bytes": 201326592,
        "sha256": "fe3c3e31379b0327d2c56c10383da57adfd86ad1ba0b84d08bab8695bc442e5d"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.055",
        "bytes": 201326592,
        "sha256": "5ac77015c9a30ac48a4aad22bceb52e927230a4671b9fc80af683ffd6bf38074"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.056",
        "bytes": 201326592,
        "sha256": "7df8bc832b1d30bcbf8be9b457b3825362c22f5e9c74e230d954a943295909fe"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.057",
        "bytes": 201326592,
        "sha256": "8a0377429e0d61099f5015b205848a85372fc11ef0a6765b9554f456e6cc4230"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.058",
        "bytes": 201326592,
        "sha256": "0d5573d7fb9b4fe9072fa30ea451360df6d121eedb07c2ca8454da14d492c95f"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.059",
        "bytes": 201326592,
        "sha256": "4e3843b48e7541e4dd69c38c646a483ac49dcd4c56239ec8104798814e3fe76e"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.060",
        "bytes": 201326592,
        "sha256": "0838c025ac486d0834aa8a0802aafd46b02be0232a29d73c514e0ae68da175e2"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.061",
        "bytes": 201326592,
        "sha256": "7683b8d3a6e2e5d26dc97a5204b76f7830bb0f23c7fe79687b1a11eb7f2cbd9f"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.062",
        "bytes": 201326592,
        "sha256": "ec674990e46464c3894a367521fa0b3e290a14ac878601081440159d894250b1"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.063",
        "bytes": 201326592,
        "sha256": "1f506dbbd6dbbb60421d02801aed2bcae51f42ba48af8d7f0fb9f11e59dc40fd"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.064",
        "bytes": 201326592,
        "sha256": "b5df92d816a38bd2008f0fcb3e01b1d925e7605957712bb0b85e00a2a6dd8537"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.065",
        "bytes": 201326592,
        "sha256": "c99f7937ae957a2cd416e31cd8e41bbbea1f4372ac98b2c05c93eead75a91752"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.066",
        "bytes": 201326592,
        "sha256": "116ff9d4b3113fa5476e6a513bb7d55b5a8f33fd6c62b3512f947073b55cbed3"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.067",
        "bytes": 201326592,
        "sha256": "0034a19db0279bb483547a480c2012f5f1484b6f16620d0a7e7287a284af2626"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.068",
        "bytes": 201326592,
        "sha256": "6c9544116b8105340b23d86f8303333a7b628cf63d5bea8ddb70497bd3a31d8c"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.069",
        "bytes": 201326592,
        "sha256": "0d2346c32cb7105a214693173badd1b3f12df1174033a96722ee2c45ce333350"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.070",
        "bytes": 201326592,
        "sha256": "f038fc244e5a345eef1631e86a7ac6035b2d7db18aad106c626d20fb50b8934b"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.071",
        "bytes": 201326592,
        "sha256": "503999c0b37b4774facbbccf9606e4a1985cf2242ce30b2a5c3a81c30e4090fd"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.072",
        "bytes": 201326592,
        "sha256": "94b0a5ba9a2554a8aa211706a630a86cb57f7eece16c3f7451c77cb03cfed4cd"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.073",
        "bytes": 201326592,
        "sha256": "9dc994fae328494bc60887b060505445c0e55619ef2f2e08cb5dbe212420f7bc"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.074",
        "bytes": 201326592,
        "sha256": "f754ffe8c0d007a79e5a0d9fa21f92019f00abe701e7f7749a7bf018048b411d"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.075",
        "bytes": 201326592,
        "sha256": "f7575ef935527d73ff8cc069ae26286de45a4885138587f5924f9fbd47df0bad"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.076",
        "bytes": 201326592,
        "sha256": "5bb9f0b59ac2c8a436b4ac1e46717ae974a15d54ffc108d775b0300535e793bb"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.077",
        "bytes": 201326592,
        "sha256": "93e47d71426d8eb3e2187936fedf713397b6c29e270244963ac59fd7a655ce4e"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.078",
        "bytes": 201326592,
        "sha256": "a9706d45e97d49824ac143149d9f92007a2c7860ff9bc502eaae13506810dd22"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.079",
        "bytes": 201326592,
        "sha256": "f87688245bb024b2ea68d4d995fab8f7bc27ce5a39819dceb5975445368cc4cd"
      },
      {
        "name": "41-4K-Cinema-DCP.zip.080",
        "bytes": 93614408,
        "sha256": "97ea7e26b6ab624d0b9a0a7b2b28dc9acd58e3b1ba09be24e68ebc337399558f"
      }
    ],
    "archive": "41-4K-Cinema-DCP.zip",
    "archive_sha256": "b84318e7a4731a419238fe0f948c3a62a14327e55a1204d93cda9ac99817e16a",
    "length": 15998415176
  }
}''')
GROUPS = json.loads(r'''{
  "film": [
    "01",
    "10"
  ],
  "hd": [
    "02",
    "10",
    "11"
  ],
  "rain": [
    "03",
    "04",
    "11",
    "23",
    "24"
  ],
  "hall": [
    "02",
    "03",
    "04",
    "08",
    "10",
    "11",
    "31",
    "32",
    "33"
  ],
  "edit": [
    "02",
    "26",
    "32"
  ],
  "studio": [
    "21",
    "22",
    "23",
    "24",
    "25",
    "26",
    "27",
    "28",
    "29"
  ],
  "screen": [
    "31",
    "32",
    "33"
  ],
  "cinema": [
    "41"
  ],
  "all": [
    "01",
    "02",
    "03",
    "04",
    "05",
    "06",
    "07",
    "08",
    "09",
    "10",
    "11",
    "21",
    "22",
    "23",
    "24",
    "25",
    "26",
    "27",
    "28",
    "29",
    "31",
    "32",
    "33",
    "41"
  ]
}''')

def note(*a):
    print(*a, flush=True)

def filename(root, path):
    parts = PurePosixPath(path).parts
    if not parts or PurePosixPath(path).is_absolute() or any(
            (x in ('.', '..') or ':' in x or '\\' in x or x != x.rstrip(' .')) for x in parts):
        raise ValueError('Invalid filename')
    parent = root
    for part in parts:
        parent = parent / part
        if parent.is_symlink() or getattr(parent, 'is_junction', lambda: False)():
            raise ValueError('Link in destination: ' + path)
    parent.resolve().relative_to(root)
    return parent

def digest(src):
    h = hashlib.sha256()
    while True:
        block = src.read(CHUNK)
        if not block:
            return h.hexdigest()
        h.update(block)

def matches(path, entry):
    if not path.is_file() or path.stat().st_size != entry['bytes']:
        return False
    with path.open('rb') as f:
        return digest(f) == entry['sha256']

def existing(path, entry):
    if not path.exists():
        return False
    if not matches(path, entry):
        raise ValueError('Existing file differs. Keep it and choose a fresh directory: ' + str(path))
    return True

def publish(temp, final, entry):
    # Never replace an existing, user-edited film or scene.
    if existing(final, entry):
        return
    try:
        os.link(temp, final)
    except (OSError, NotImplementedError):
        # This also works on removable drives without hard links.
        if os.name == 'nt':
            os.rename(temp, final)  # Windows fails if final already exists.
        else:
            with temp.open('rb') as src, final.open('xb') as dest:
                shutil.copyfileobj(src, dest, CHUNK)
            if not matches(final, entry):
                raise IOError('Copy verification failed: ' + str(final))
    if temp.exists():
        temp.unlink()  # Only our private verified staging file.

def safe_url(url):
    u = urllib.parse.urlsplit(url)
    host = (u.hostname or '').lower()
    return (u.scheme == 'https' and not u.username and not u.password
            and u.port in (None, 443) and (host == 'github.com'
            or host.endswith('.githubusercontent.com')
            or host in ('github-releases.githubusercontent.com',
                        'github-production-release-asset-2e65be.s3.amazonaws.com')))

class GitHubRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, response, code, msg, headers, url):
        if not safe_url(url):
            raise ValueError('Unexpected download redirect. Please use the GitHub release page.')
        return super().redirect_request(req, response, code, msg, headers, url)

def fetch(entry, tag, destination):
    if existing(destination, entry):
        note('✓', destination.name)
        return
    name = entry['name']
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]+', name) or not re.fullmatch(r'v[0-9a-z.-]+', tag):
        raise ValueError('Bad release identifier')
    url = PROJECT + '/releases/download/' + tag + '/' + name
    if name in MIRRORS:
        # Two small packs also ship with the repository for offline readers.
        local = Path(__file__).resolve().parent / name
        if not local.is_symlink() and matches(local, entry):
            with local.open('rb') as original:
                transfer(original, destination, dict(entry, path=name), False)
            note('✓', name, '(local)')
            return
        url = PROJECT + '/raw/refs/heads/main/' + name
    destination.parent.mkdir(parents=True, exist_ok=True)
    tmp = filename(destination.parent, '.' + name + '.' + entry['sha256'][:16] + '.part')
    opener = urllib.request.build_opener(GitHubRedirect())
    for attempt in range(6):
        if tmp.exists() and (not tmp.is_file() or tmp.stat().st_nlink > 1):
            raise ValueError('Unexpected staging file: ' + str(tmp))
        start = tmp.stat().st_size if tmp.exists() else 0
        expected = entry['bytes']
        if start > expected:
            raise ValueError('Oversized partial file. Choose a new destination.')
        if start == expected:
            break
        headers = {'User-Agent': 'Where-the-Water-Leads/1.0 (film release download)',
                   'Accept-Encoding': 'identity'}
        if start:
            headers['Range'] = 'bytes=%d-' % start
        note('↓', name, '%.1f / %.1f MB' % (start/1e6, expected/1e6))
        try:
            req = urllib.request.Request(url, headers=headers)
            with opener.open(req, timeout=120) as response:
                if not safe_url(response.geturl()):
                    raise ValueError('Unexpected download URL')
                if response.status == 206:
                    size = re.fullmatch(r'bytes (\d+)-(\d+)/(\d+)', response.getheader('Content-Range', ''))
                    if not size or int(size[1]) != start or int(size[3]) != expected or int(size[2]) != expected - 1:
                        raise ValueError('Bad resume response: ' + name)
                elif response.status == 200:
                    if start:
                        # If the host ignores Range, compare the previous bytes and retain them.
                        with tmp.open('rb') as old:
                            todo = start
                            while todo:
                                b = old.read(min(CHUNK, todo))
                                if not b or response.read(len(b)) != b:
                                    raise ValueError('Partial file differs: ' + str(tmp))
                                todo -= len(b)
                else:
                    raise OSError('HTTP %d' % response.status)
                next_report = time.monotonic() + 12
                with tmp.open('ab' if tmp.exists() else 'xb') as dest:
                    if dest.tell() != start:
                        raise ValueError('Staging file changed. Restart the command.')
                    while True:
                        b = response.read(CHUNK)
                        if not b:
                            break
                        if dest.tell() + len(b) > expected:
                            raise ValueError('Download size exceeds catalogue for ' + name)
                        dest.write(b)
                        if time.monotonic() >= next_report:
                            note(' ', name, '%.1f%%' % (dest.tell()*100/expected))
                            next_report = time.monotonic() + 12
                if tmp.stat().st_size != expected:
                    raise OSError('Transfer interrupted')
                break
        except (OSError, http.client.HTTPException) as err:
            status = getattr(err, 'code', None)
            if status in (401, 403, 404, 410):
                raise RuntimeError('Check the public release for ' + name + ' (HTTP %s)' % status) from None
            if attempt == 5 or getattr(err, 'errno', None) in (13, 28):
                raise RuntimeError('Download stopped at ' + name + '. Check the network and disk, then retry.') from None
            time.sleep(min(25, 2 ** (attempt+1)))
    if not matches(tmp, entry):
        raise ValueError('Failed SHA-256. Retained for inspection: ' + str(tmp))
    publish(tmp, destination, entry)
    note('✓', name)

class Joined(io.RawIOBase):

    def __init__(self, parts):
        super().__init__()
        self.paths = parts
        self.ends = [0]
        self.pos = 0
        self.f = None
        self.i = -1
        for p in parts:
            self.ends.append(self.ends[-1] + p.stat().st_size)

    def tell(self):
        return self.pos

    def readable(self):
        return True

    def seekable(self):
        return True

    def seek(self, off, whence=0):
        n = off + (0, self.pos, self.ends[-1])[whence]
        if n < 0:
            raise OSError('before start')
        self.pos = n
        return self.pos

    def read(self, count=-1):
        if count < 0:
            count = self.ends[-1] - self.pos
        if count <= 0 or self.pos >= self.ends[-1]:
            return b''
        out = []
        while count and self.pos < self.ends[-1]:
            i = bisect.bisect_right(self.ends, self.pos) - 1
            if self.i != i:
                if self.f:
                    self.f.close()
                self.f = self.paths[i].open('rb')
                self.i = i
            n = min(count, self.ends[i + 1] - self.pos)
            self.f.seek(self.pos - self.ends[i])
            b = self.f.read(n)
            if len(b) != n:
                raise OSError('truncated part')
            self.pos += n
            count -= n
            out.append(b)
        return b''.join(out)

    def close(self):
        if self.f:
            self.f.close()
        super().close()

def transfer(src, path, entry, simulate):
    if not simulate:
        path.parent.mkdir(exist_ok=True, parents=True)
        f = tempfile.NamedTemporaryFile(dir=path.parent, prefix='.water-', suffix='.tmp', delete=False)
    else:
        f = None
    count = 0
    h = hashlib.sha256()
    try:
        while True:
            b = src.read(CHUNK)
            if not b:
                break
            count += len(b)
            if count > entry['bytes']:
                raise ValueError('Unexpected source length')
            h.update(b)
            if f:
                f.write(b)
        if count != entry['bytes'] or h.hexdigest() != entry['sha256']:
            raise ValueError('Source verification failed: ' + entry['path'])
        if f:
            f.close()
            publish(Path(f.name), path, entry)
    finally:
        if f:
            f.close()
            if Path(f.name).is_file():
                Path(f.name).unlink()

def unpack(key, args):
    group = CATALOGUE[key]
    note('\n['+key+']', group['title'])
    outputs = [(filename(args.root, m['path']), m) for m in group['members']]
    if not args.test_parts:
        ready = [existing(p, m) for p, m in outputs]
        if all(ready):
            note('✓', len(outputs), 'files verified')
            return
        if args.verify:
            raise FileNotFoundError('Missing: '+ ', '.join(m['path'] for (p,m), ok in zip(outputs,ready) if not ok))
    if group['format'] == 'file' and not args.offline:
        fetch(group['assets'][0], group['tag'], outputs[0][0])
        return
    source = args.offline or filename(args.root, '.volumes')
    paths = []
    for a in group['assets']:
        path = filename(source, a['name'])
        if args.offline:
            if not existing(path, a):
                raise FileNotFoundError('Missing: ' + a['name'])
        else:
            fetch(a, group['tag'], path)
        paths.append(path)
    if group['format'] == 'file':
        with paths[0].open('rb') as f:
            transfer(f, *outputs[0], args.test_parts)
    else:
        with Joined(paths) as spans, zipfile.ZipFile(spans) as z:
            if z.namelist() != [m['path'] for p, m in outputs]:
                raise ValueError('ZIP entries differ from catalogue')
            for path, m in outputs:
                if not args.test_parts and existing(path, m):
                    continue
                with z.open(m['path']) as src:
                    transfer(src, path, m, args.test_parts)
    note('✓', key, len(outputs), 'files verified')

def main(argv=None):
    ap = argparse.ArgumentParser(description='循水而行 / Where the Water Leads · GitHub download & SHA-256 restoration')
    ap.add_argument('parts', nargs='*', help='One or more edition numbers, e.g. 01 or 02 10 11')
    ap.add_argument('-d','--dest', default='Where-the-Water-Leads', type=Path, help='Destination folder')
    ap.add_argument('--offline', metavar='DIR', type=Path, help='Only use previously downloaded assets from DIR')
    ap.add_argument('--verify', action='store_true', help='Check restored files without downloading or writing')
    ap.add_argument('--test-parts', action='store_true', help='With --offline, check volumes and contents without extracting')
    a = ap.parse_args(argv)
    if a.test_parts and (not a.offline or a.verify):
        ap.error('--test-parts needs --offline and cannot be combined with --verify')
    if a.offline and a.verify:
        ap.error('Use --verify alone for installed files')
    if not a.parts:
        for key, item in sorted(CATALOGUE.items()):
            note(key, '%9.1f MB' % (sum(x['bytes'] for x in item['assets'])/1e6), item['title'])
        note('\n' + '\n'.join(k+' = ' + ' '.join(v) for k,v in GROUPS.items()))
        note('\npython get_film.py 01\npython get_film.py --help')
        return
    keys = []
    for word in a.parts:
        for k in GROUPS.get(word, [word.zfill(2)]):
            if k not in CATALOGUE:
                ap.error('Unknown edition: ' + k)
            if k not in keys:
                keys.append(k)
    a.root = a.dest.expanduser().resolve()
    if a.offline:
        a.offline = a.offline.expanduser().resolve()
    requests = sum(sum(v['bytes'] for v in CATALOGUE[k]['members']) for k in keys)
    note('Content size / 还原容量: %.2f GB' % (requests/1e9))
    if not a.offline and not a.verify:
        downloads = sum(sum(v['bytes'] for v in CATALOGUE[k]['assets']) for k in keys if CATALOGUE[k]['format'] != 'file')
        note('Volumes kept / 另存分卷: %.2f GB' % (downloads/1e9))
    for k in keys:
        unpack(k, a)
    note('\n✓ SHA-256 OK', len(keys), 'editions')
    if not a.verify and not a.test_parts:
        note(a.root)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('\n暂停。重跑同一命令可以继续。 / Paused. Repeat the command to resume.', file=sys.stderr)
        sys.exit(130)
    except Exception as e:
        print('未完成 / Incomplete:', str(e), file=sys.stderr)
        sys.exit(1)
