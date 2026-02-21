# wuzhuang 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    yanzhen["延真楼 (yanzhen)"]
    sleep["睡房 (sleep)"]
    westway6["西小廊 (westway6)"]
    houyuan["后院 (houyuan)"]
    xiguadi["西瓜地 (xiguadi)"]
    eastway4["东小廊 (eastway4)"]
    wzgmaze8["八卦桥 (wzgmaze8)"]
    houdian["后殿 (houdian)"]
    mudanting["牡丹亭 (mudanting)"]
    shuofa["说法堂 (shuofa)"]
    eastway6["东小廊 (eastway6)"]
    southpool["荷塘边 (southpool)"]
    epiandian["东偏殿 (epiandian)"]
    wzgmaze1["八卦桥 (wzgmaze1)"]
    secondgate["二山门 (secondgate)"]
    huludi["葫芦地 (huludi)"]
    huangguadi["黄瓜地 (huangguadi)"]
    inpool["荷塘中 (inpool)"]
    eastway3["东小廊 (eastway3)"]
    anshi-more1["亭底秘室 (anshi-more1)"]
    guangchang["殿前广场 (guangchang)"]
    baicaidi["白菜地 (baicaidi)"]
    wzgmaze7["八卦桥 (wzgmaze7)"]
    northpool["荷塘边 (northpool)"]
    wzgmaze5["八卦桥 (wzgmaze5)"]
    wangxian["望仙台 (wangxian)"]
    jiangjing["讲经堂 (jiangjing)"]
    shaoxiang["烧香坊 (shaoxiang)"]
    qiezidi["茄子地 (qiezidi)"]
    xunzhen["寻真台 (xunzhen)"]
    eastway5["东小廊 (eastway5)"]
    shanlu1["山路 (shanlu1)"]
    wzgmaze6["八卦桥 (wzgmaze6)"]
    linyin2["林荫小道 (linyin2)"]
    westway3["西小廊 (westway3)"]
    guge["鼓阁 (guge)"]
    wzgmaze2["八卦桥 (wzgmaze2)"]
    linkway["青砖道 (linkway)"]
    zhengdian["正殿 (zhengdian)"]
    eastway2["东小廊 (eastway2)"]
    wzgmaze3["八卦桥 (wzgmaze3)"]
    wpiandian["西偏殿 (wpiandian)"]
    linyin1["林荫小道 (linyin1)"]
    shanlu2["山路 (shanlu2)"]
    westway1["西小廊 (westway1)"]
    anshi["亭底暗室 (anshi)"]
    zaifang["斋房 (zaifang)"]
    shuoyaopu["芍药圃 (shuoyaopu)"]
    renshenguo-yuan["人参果园 (renshenguo-yuan)"]
    juyuan["菊园 (juyuan)"]
    eastway1["东小廊 (eastway1)"]
    westway2["西小廊 (westway2)"]
    zongge["钟阁 (zongge)"]
    luobodi["萝卜地 (luobodi)"]
    westway5["西小廊 (westway5)"]
    westway4["西小廊 (westway4)"]
    gate["观门 (gate)"]
    chengyun["乘云阁 (chengyun)"]
    wzgmaze4["八卦桥 (wzgmaze4)"]
    anshi --"up"--> mudanting
    anshi-more1 --"out"--> anshi
    baicaidi --"nw"--> xiguadi
    eastway1 --"n"--> eastway2
    eastway1 --"w"--> guangchang
    eastway2 --"n"--> eastway3
    eastway2 --"w"--> epiandian
    eastway3 --"e"--> zongge
    eastway3 --"n"--> eastway4
    eastway4 --"n"--> eastway5
    eastway5 --"n"--> eastway6
    eastway5 --"w"--> zaifang
    eastway6 --"w"--> houdian
    epiandian --"n"--> shuofa
    epiandian --"w"--> zhengdian
    gate --"nu"--> shaoxiang
    guangchang --"e"--> eastway1
    guangchang --"enter"--> zhengdian
    guangchang --"w"--> westway1
    houdian --"e"--> eastway6
    houdian --"w"--> westway6
    houyuan --"s"--> houdian
    huangguadi --"ne"--> qiezidi
    huangguadi --"nw"--> luobodi
    huludi --"s"--> luobodi
    jiangjing --"eu"--> yanzhen
    juyuan --"nw"--> shuoyaopu
    juyuan --"s"--> houyuan
    linkway --"nu"--> guangchang
    linyin1 --"n"--> linyin2
    linyin2 --"nu"--> gate
    luobodi --"se"--> huangguadi
    mudanting --"down"--> anshi
    mudanting --"n"--> southpool
    northpool --"n"--> huangguadi
    qiezidi --"n"--> baicaidi
    secondgate --"n"--> linkway
    shanlu2 --"sd"--> shanlu1
    shaoxiang --"nu"--> secondgate
    shuofa --"wu"--> yanzhen
    shuoyaopu --"n"--> southpool
    southpool --"n"--> wzgmaze1
    southpool --"se"--> mudanting
    westway1 --"e"--> guangchang
    westway1 --"n"--> westway2
    westway2 --"e"--> wpiandian
    westway2 --"n"--> westway3
    westway3 --"n"--> westway4
    westway3 --"w"--> guge
    westway4 --"n"--> westway5
    westway5 --"e"--> sleep
    westway5 --"n"--> westway6
    westway6 --"e"--> houdian
    wpiandian --"e"--> zhengdian
    wpiandian --"w"--> westway2
    wzgmaze1 --"ne"--> wzgmaze2
    wzgmaze1 --"nw"--> wzgmaze8
    wzgmaze2 --"ne"--> wzgmaze3
    wzgmaze2 --"nw"--> wzgmaze6
    wzgmaze3 --"nw"--> wzgmaze4
    wzgmaze3 --"sw"--> wzgmaze2
    wzgmaze4 --"se"--> wzgmaze3
    wzgmaze4 --"sw"--> wzgmaze8
    wzgmaze5 --"se"--> wzgmaze4
    wzgmaze5 --"sw"--> wzgmaze6
    wzgmaze6 --"ne"--> wzgmaze5
    wzgmaze6 --"sw"--> wzgmaze7
    wzgmaze7 --"ne"--> wzgmaze6
    wzgmaze7 --"se"--> wzgmaze8
    wzgmaze8 --"ne"--> wzgmaze4
    wzgmaze8 --"nw"--> wzgmaze7
    xiguadi --"sw"--> huludi
    yanzhen --"up"--> chengyun
    yanzhen --"wd"--> jiangjing
    zhengdian --"e"--> epiandian
    zhengdian --"w"--> wpiandian
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：anshi （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: anshi (亭底暗室)
  - `亭底暗室 (anshi)`  --[up]-->  `牡丹亭 (mudanting)`
  - `牡丹亭 (mudanting)`  --[north]-->  `荷塘边 (southpool)`

### 段落 2
- **起点**: anshi-more1 (亭底秘室)
- **路径**: 孤立节点或已访问。

### 段落 3
- **起点**: baicaidi (白菜地)
  - `白菜地 (baicaidi)`  --[northwest]-->  `西瓜地 (xiguadi)`
  - `西瓜地 (xiguadi)`  --[southwest]-->  `葫芦地 (huludi)`
  - `葫芦地 (huludi)`  --[south]-->  `萝卜地 (luobodi)`
  - `萝卜地 (luobodi)`  --[southeast]-->  `黄瓜地 (huangguadi)`
  - `黄瓜地 (huangguadi)`  --[northeast]-->  `茄子地 (qiezidi)`

### 段落 4
- **起点**: chengyun (乘云阁)
- **路径**: 孤立节点或已访问。

### 段落 5
- **起点**: eastway1 (东小廊)
  - `东小廊 (eastway1)`  --[north]-->  `东小廊 (eastway2)`
  - `东小廊 (eastway2)`  --[north]-->  `东小廊 (eastway3)`
  - `东小廊 (eastway3)`  --[east]-->  `钟阁 (zongge)`

### 段落 6
- **起点**: eastway4 (东小廊)
  - `东小廊 (eastway4)`  --[north]-->  `东小廊 (eastway5)`
  - `东小廊 (eastway5)`  --[north]-->  `东小廊 (eastway6)`
  - `东小廊 (eastway6)`  --[west]-->  `后殿 (houdian)`
  - `后殿 (houdian)`  --[west]-->  `西小廊 (westway6)`

### 段落 7
- **起点**: epiandian (东偏殿)
  - `东偏殿 (epiandian)`  --[north]-->  `说法堂 (shuofa)`
  - `说法堂 (shuofa)`  --[westup]-->  `延真楼 (yanzhen)`
  - `延真楼 (yanzhen)`  --[westdown]-->  `讲经堂 (jiangjing)`

### 段落 8
- **起点**: gate (观门)
  - `观门 (gate)`  --[northup]-->  `烧香坊 (shaoxiang)`
  - `烧香坊 (shaoxiang)`  --[northup]-->  `二山门 (secondgate)`
  - `二山门 (secondgate)`  --[north]-->  `青砖道 (linkway)`
  - `青砖道 (linkway)`  --[northup]-->  `殿前广场 (guangchang)`
  - `殿前广场 (guangchang)`  --[enter]-->  `正殿 (zhengdian)`
  - `正殿 (zhengdian)`  --[west]-->  `西偏殿 (wpiandian)`
  - `西偏殿 (wpiandian)`  --[west]-->  `西小廊 (westway2)`
  - `西小廊 (westway2)`  --[north]-->  `西小廊 (westway3)`
  - `西小廊 (westway3)`  --[north]-->  `西小廊 (westway4)`
  - `西小廊 (westway4)`  --[north]-->  `西小廊 (westway5)`
  - `西小廊 (westway5)`  --[east]-->  `睡房 (sleep)`

### 段落 9
- **起点**: guge (鼓阁)
- **路径**: 孤立节点或已访问。

### 段落 10
- **起点**: houyuan (后院)
- **路径**: 孤立节点或已访问。

### 段落 11
- **起点**: inpool (荷塘中)
- **路径**: 孤立节点或已访问。

### 段落 12
- **起点**: juyuan (菊园)
  - `菊园 (juyuan)`  --[northwest]-->  `芍药圃 (shuoyaopu)`

### 段落 13
- **起点**: linyin1 (林荫小道)
  - `林荫小道 (linyin1)`  --[north]-->  `林荫小道 (linyin2)`
  - `林荫小道 (linyin2)`  --[northup]-->  `观门 (gate)`
  - `观门 (gate)`  --[northup]-->  `烧香坊 (shaoxiang)`
  - `烧香坊 (shaoxiang)`  --[northup]-->  `二山门 (secondgate)`
  - `二山门 (secondgate)`  --[north]-->  `青砖道 (linkway)`
  - `青砖道 (linkway)`  --[northup]-->  `殿前广场 (guangchang)`
  - `殿前广场 (guangchang)`  --[west]-->  `西小廊 (westway1)`
  - `西小廊 (westway1)`  --[east]-->  `殿前广场 (guangchang)`
  - `殿前广场 (guangchang)`  --[east]-->  `东小廊 (eastway1)`
  - `东小廊 (eastway1)`  --[north]-->  `东小廊 (eastway2)`
  - `东小廊 (eastway2)`  --[north]-->  `东小廊 (eastway3)`
  - `东小廊 (eastway3)`  --[north]-->  `东小廊 (eastway4)`
  - `东小廊 (eastway4)`  --[north]-->  `东小廊 (eastway5)`
  - `东小廊 (eastway5)`  --[west]-->  `斋房 (zaifang)`

### 段落 14
- **起点**: northpool (荷塘边)
- **路径**: 孤立节点或已访问。

### 段落 15
- **起点**: renshenguo-yuan (人参果园)
- **路径**: 孤立节点或已访问。

### 段落 16
- **起点**: shanlu1 (山路)
- **路径**: 孤立节点或已访问。

### 段落 17
- **起点**: shanlu2 (山路)
- **路径**: 孤立节点或已访问。

### 段落 18
- **起点**: wangxian (望仙台)
- **路径**: 孤立节点或已访问。

### 段落 19
- **起点**: xunzhen (寻真台)
- **路径**: 孤立节点或已访问。

