# zhujie 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    shanlu8["山路 (shanlu8)"]
    da["大厅 (da)"]
    shanlu16["山路 (shanlu16)"]
    shimen["石门 (shimen)"]
    cang["仓库 (cang)"]
    shi["石牢 (shi)"]
    shanlu17["山路 (shanlu17)"]
    shanlu5["山路 (shanlu5)"]
    guo["过道 (guo)"]
    zou["走廊 (zou)"]
    wai["外宫 (wai)"]
    shanlu1["山路 (shanlu1)"]
    shanlu9["山路 (shanlu9)"]
    shanlu18["山路 (shanlu18)"]
    zhong["中宫 (zhong)"]
    shanlu6["山路 (shanlu6)"]
    shanlu15["山路 (shanlu15)"]
    shanlu14["山路 (shanlu14)"]
    pian["偏宫 (pian)"]
    shanlu3["山路 (shanlu3)"]
    shanlu11["山路 (shanlu11)"]
    shanlu13["山路 (shanlu13)"]
    shanlu2["山路 (shanlu2)"]
    can["餐厅 (can)"]
    shanlu12["山路 (shanlu12)"]
    nei["内宫 (nei)"]
    shanlu4["山路 (shanlu4)"]
    shanlu7["山路 (shanlu7)"]
    shanlu10["山路 (shanlu10)"]
    can --"ne"--> cang
    can --"w"--> shimen
    cang --"sw"--> can
    da --"se"--> shimen
    da --"w"--> zou
    guo --"ne"--> zou
    guo --"w"--> wai
    nei --"ne"--> pian
    pian --"e"--> zhong
    pian --"sw"--> nei
    shanlu1 --"e"--> shanlu2
    shanlu1 --"sw"--> shanlu5
    shanlu10 --"e"--> shanlu11
    shanlu10 --"ne"--> shimen
    shanlu10 --"w"--> shanlu9
    shanlu11 --"se"--> shanlu14
    shanlu11 --"w"--> shanlu10
    shanlu12 --"nu"--> shanlu8
    shanlu12 --"sw"--> shanlu14
    shanlu13 --"nu"--> shanlu9
    shanlu13 --"sw"--> shanlu15
    shanlu14 --"ne"--> shanlu12
    shanlu14 --"nw"--> shanlu11
    shanlu15 --"ne"--> shanlu13
    shanlu15 --"se"--> shanlu16
    shanlu16 --"nw"--> shanlu15
    shanlu16 --"sd"--> shanlu17
    shanlu17 --"nu"--> shanlu16
    shanlu17 --"sw"--> shanlu18
    shanlu18 --"ne"--> shanlu17
    shanlu2 --"e"--> shanlu3
    shanlu2 --"w"--> shanlu1
    shanlu3 --"e"--> shanlu4
    shanlu3 --"w"--> shanlu2
    shanlu4 --"se"--> shanlu6
    shanlu4 --"w"--> shanlu3
    shanlu5 --"ne"--> shanlu1
    shanlu5 --"sw"--> shanlu7
    shanlu6 --"nw"--> shanlu4
    shanlu6 --"sw"--> shanlu8
    shanlu7 --"ne"--> shanlu5
    shanlu7 --"se"--> shanlu9
    shanlu8 --"ne"--> shanlu6
    shanlu8 --"sd"--> shanlu12
    shanlu9 --"e"--> shanlu10
    shanlu9 --"nw"--> shanlu7
    shanlu9 --"sd"--> shanlu13
    shimen --"e"--> can
    shimen --"nw"--> da
    shimen --"sw"--> shanlu10
    wai --"e"--> guo
    wai --"nw"--> zhong
    zhong --"se"--> wai
    zhong --"w"--> pian
    zou --"e"--> da
    zou --"sw"--> guo
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：shanlu11 （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: shanlu11 (山路)
  - `山路 (shanlu11)`  --[southeast]-->  `山路 (shanlu14)`
  - `山路 (shanlu14)`  --[northeast]-->  `山路 (shanlu12)`
  - `山路 (shanlu12)`  --[northup]-->  `山路 (shanlu8)`
  - `山路 (shanlu8)`  --[northeast]-->  `山路 (shanlu6)`
  - `山路 (shanlu6)`  --[northwest]-->  `山路 (shanlu4)`
  - `山路 (shanlu4)`  --[west]-->  `山路 (shanlu3)`
  - `山路 (shanlu3)`  --[west]-->  `山路 (shanlu2)`
  - `山路 (shanlu2)`  --[west]-->  `山路 (shanlu1)`
  - `山路 (shanlu1)`  --[southwest]-->  `山路 (shanlu5)`
  - `山路 (shanlu5)`  --[southwest]-->  `山路 (shanlu7)`
  - `山路 (shanlu7)`  --[southeast]-->  `山路 (shanlu9)`
  - `山路 (shanlu9)`  --[east]-->  `山路 (shanlu10)`
  - `山路 (shanlu10)`  --[northeast]-->  `石门 (shimen)`
  - `石门 (shimen)`  --[east]-->  `餐厅 (can)`
  - `餐厅 (can)`  --[northeast]-->  `仓库 (cang)`
  - `仓库 (cang)`  --[southwest]-->  `餐厅 (can)`
  - `餐厅 (can)`  --[west]-->  `石门 (shimen)`
  - `石门 (shimen)`  --[northwest]-->  `大厅 (da)`
  - `大厅 (da)`  --[west]-->  `走廊 (zou)`
  - `走廊 (zou)`  --[southwest]-->  `过道 (guo)`
  - `过道 (guo)`  --[west]-->  `外宫 (wai)`
  - `外宫 (wai)`  --[northwest]-->  `中宫 (zhong)`
  - `中宫 (zhong)`  --[west]-->  `偏宫 (pian)`
  - `偏宫 (pian)`  --[southwest]-->  `内宫 (nei)`
  - `内宫 (nei)`  --[northeast]-->  `偏宫 (pian)`
  - `偏宫 (pian)`  --[east]-->  `中宫 (zhong)`
  - `中宫 (zhong)`  --[southeast]-->  `外宫 (wai)`
  - `外宫 (wai)`  --[east]-->  `过道 (guo)`
  - `过道 (guo)`  --[northeast]-->  `走廊 (zou)`
  - `走廊 (zou)`  --[east]-->  `大厅 (da)`
  - `大厅 (da)`  --[southeast]-->  `石门 (shimen)`
  - `石门 (shimen)`  --[southwest]-->  `山路 (shanlu10)`
  - `山路 (shanlu10)`  --[west]-->  `山路 (shanlu9)`
  - `山路 (shanlu9)`  --[southdown]-->  `山路 (shanlu13)`
  - `山路 (shanlu13)`  --[southwest]-->  `山路 (shanlu15)`
  - `山路 (shanlu15)`  --[southeast]-->  `山路 (shanlu16)`
  - `山路 (shanlu16)`  --[southdown]-->  `山路 (shanlu17)`
  - `山路 (shanlu17)`  --[southwest]-->  `山路 (shanlu18)`

### 段落 2
- **起点**: shi (石牢)
- **路径**: 孤立节点或已访问。

