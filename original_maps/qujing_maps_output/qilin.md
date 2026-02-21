# qilin 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    polu1["坡路 (polu1)"]
    dongnei["洞内 (dongnei)"]
    dongkou["洞口 (dongkou)"]
    polu3["坡路 (polu3)"]
    hougong["后宫 (hougong)"]
    shan24["山环路 (shan24)"]
    piangong["偏宫 (piangong)"]
    yading["崖顶 (yading)"]
    chenglei["承雷石 (chenglei)"]
    shankou["山口 (shankou)"]
    shuaifu["帅府宫 (shuaifu)"]
    yutai["玉台 (yutai)"]
    polu2["坡路 (polu2)"]
    shan11["山环路 (shan11)"]
    shan14["山环路 (shan14)"]
    dinglu["鼎炉厅 (dinglu)"]
    polu4["坡路 (polu4)"]
    shan22["山环路 (shan22)"]
    shan23["山环路 (shan23)"]
    shan21["山环路 (shan21)"]
    shan13["山环路 (shan13)"]
    bopi["剥皮亭 (bopi)"]
    shan12["山环路 (shan12)"]
    bopi --"nw"--> piangong
    bopi --"w"--> dongnei
    chenglei --"left"--> shan12
    chenglei --"right"--> shan13
    dinglu --"e"--> piangong
    dinglu --"nw"--> shuaifu
    dinglu --"se"--> dongnei
    dongkou --"ed"--> yading
    dongkou --"ne"--> dongnei
    dongnei --"e"--> bopi
    dongnei --"ne"--> piangong
    dongnei --"nw"--> dinglu
    dongnei --"sw"--> dongkou
    hougong --"sw"--> piangong
    piangong --"ne"--> hougong
    piangong --"se"--> bopi
    piangong --"w"--> dinglu
    polu1 --"eu"--> polu2
    polu2 --"eu"--> polu3
    polu2 --"wd"--> polu1
    polu3 --"se"--> polu4
    polu3 --"wd"--> polu2
    polu4 --"nw"--> polu3
    shan11 --"left"--> shan14
    shan11 --"right"--> yutai
    shan12 --"left"--> yutai
    shan12 --"right"--> chenglei
    shan13 --"left"--> chenglei
    shan13 --"right"--> shan14
    shan14 --"left"--> shan13
    shan14 --"right"--> shan11
    shan21 --"left"--> shan24
    shan21 --"right"--> shan22
    shan22 --"left"--> shan21
    shan22 --"right"--> shan23
    shan23 --"left"--> shan22
    shan23 --"right"--> shan24
    shan24 --"left"--> shan23
    shan24 --"right"--> shan21
    shankou --"nw"--> yading
    shuaifu --"se"--> dinglu
    yading --"se"--> shankou
    yading --"wu"--> dongkou
    yutai --"left"--> shan11
    yutai --"right"--> shan12
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：yutai （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: yutai (玉台)
  - `玉台 (yutai)`  --[left]-->  `山环路 (shan11)`
  - `山环路 (shan11)`  --[left]-->  `山环路 (shan14)`
  - `山环路 (shan14)`  --[left]-->  `山环路 (shan13)`
  - `山环路 (shan13)`  --[left]-->  `承雷石 (chenglei)`
  - `承雷石 (chenglei)`  --[left]-->  `山环路 (shan12)`

### 段落 2
- **起点**: bopi (剥皮亭)
  - `剥皮亭 (bopi)`  --[northwest]-->  `偏宫 (piangong)`
  - `偏宫 (piangong)`  --[northeast]-->  `后宫 (hougong)`
  - `后宫 (hougong)`  --[southwest]-->  `偏宫 (piangong)`
  - `偏宫 (piangong)`  --[west]-->  `鼎炉厅 (dinglu)`
  - `鼎炉厅 (dinglu)`  --[northwest]-->  `帅府宫 (shuaifu)`
  - `帅府宫 (shuaifu)`  --[southeast]-->  `鼎炉厅 (dinglu)`
  - `鼎炉厅 (dinglu)`  --[southeast]-->  `洞内 (dongnei)`
  - `洞内 (dongnei)`  --[southwest]-->  `洞口 (dongkou)`
  - `洞口 (dongkou)`  --[eastdown]-->  `崖顶 (yading)`
  - `崖顶 (yading)`  --[southeast]-->  `山口 (shankou)`

### 段落 3
- **起点**: polu1 (坡路)
  - `坡路 (polu1)`  --[eastup]-->  `坡路 (polu2)`
  - `坡路 (polu2)`  --[eastup]-->  `坡路 (polu3)`
  - `坡路 (polu3)`  --[southeast]-->  `坡路 (polu4)`

### 段落 4
- **起点**: shan21 (山环路)
  - `山环路 (shan21)`  --[left]-->  `山环路 (shan24)`
  - `山环路 (shan24)`  --[left]-->  `山环路 (shan23)`
  - `山环路 (shan23)`  --[left]-->  `山环路 (shan22)`

