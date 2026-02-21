# maoying 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    andao2["暗道 (andao2)"]
    shanpo7["山坡 (shanpo7)"]
    shanpo9["山坡 (shanpo9)"]
    andao3["暗道 (andao3)"]
    shanpo14["山坡 (shanpo14)"]
    tuxue3["兔穴 (tuxue3)"]
    shanpo10["山坡 (shanpo10)"]
    tuxue2["兔穴 (tuxue2)"]
    tuxue1["兔穴 (tuxue1)"]
    shanpo5["山坡 (shanpo5)"]
    shilu2["石路 (shilu2)"]
    shanpo8["山坡 (shanpo8)"]
    shanpo2["山坡 (shanpo2)"]
    shanpo11["山坡 (shanpo11)"]
    shilu4["石路 (shilu4)"]
    shanpo16["山坡 (shanpo16)"]
    shanpo13["山坡 (shanpo13)"]
    shilu1["石路 (shilu1)"]
    shanpo6["山坡 (shanpo6)"]
    andao1["暗道 (andao1)"]
    shanpo3["山坡 (shanpo3)"]
    shanpo15["山坡 (shanpo15)"]
    shanpo1["山坡 (shanpo1)"]
    shanpo12["山坡 (shanpo12)"]
    shanpo4["山坡 (shanpo4)"]
    shilu5["石路 (shilu5)"]
    shilu3["石路 (shilu3)"]
    shanpo1 --"eu"--> shanpo2
    shanpo1 --"ne"--> shilu5
    shanpo1 --"su"--> shanpo4
    shanpo1 --"sw"--> shanpo3
    shanpo10 --"nw"--> shanpo8
    shanpo10 --"sw"--> shanpo12
    shanpo11 --"nw"--> shanpo9
    shanpo11 --"se"--> shanpo13
    shanpo12 --"ne"--> shanpo10
    shanpo12 --"su"--> shanpo16
    shanpo13 --"e"--> shanpo14
    shanpo13 --"nw"--> shanpo11
    shanpo14 --"e"--> shanpo15
    shanpo14 --"w"--> shanpo13
    shanpo15 --"e"--> shanpo16
    shanpo15 --"w"--> shanpo14
    shanpo16 --"nd"--> shanpo12
    shanpo16 --"w"--> shanpo15
    shanpo2 --"se"--> shanpo5
    shanpo2 --"wd"--> shanpo1
    shanpo3 --"ne"--> shanpo1
    shanpo3 --"sw"--> shanpo7
    shanpo4 --"nd"--> shanpo1
    shanpo5 --"eu"--> shanpo6
    shanpo5 --"nw"--> shanpo2
    shanpo6 --"se"--> shanpo8
    shanpo6 --"wd"--> shanpo5
    shanpo7 --"ne"--> shanpo3
    shanpo7 --"su"--> shanpo9
    shanpo8 --"nw"--> shanpo6
    shanpo8 --"se"--> shanpo10
    shanpo9 --"nd"--> shanpo7
    shanpo9 --"se"--> shanpo11
    shilu1 --"sw"--> shilu2
    shilu2 --"ne"--> shilu1
    shilu2 --"s"--> shilu3
    shilu3 --"n"--> shilu2
    shilu3 --"se"--> shilu4
    shilu4 --"nw"--> shilu2
    shilu4 --"se"--> shilu5
    shilu5 --"nw"--> shilu4
    shilu5 --"sw"--> shanpo1
    tuxue1 --"e"--> andao1
    tuxue1 --"se"--> andao2
    tuxue2 --"sw"--> andao3
    tuxue2 --"w"--> andao1
    tuxue3 --"ne"--> andao3
    tuxue3 --"nw"--> andao2
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：shanpo1 （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: shanpo1 (山坡)
  - `山坡 (shanpo1)`  --[eastup]-->  `山坡 (shanpo2)`
  - `山坡 (shanpo2)`  --[southeast]-->  `山坡 (shanpo5)`
  - `山坡 (shanpo5)`  --[eastup]-->  `山坡 (shanpo6)`
  - `山坡 (shanpo6)`  --[southeast]-->  `山坡 (shanpo8)`
  - `山坡 (shanpo8)`  --[southeast]-->  `山坡 (shanpo10)`
  - `山坡 (shanpo10)`  --[southwest]-->  `山坡 (shanpo12)`
  - `山坡 (shanpo12)`  --[southup]-->  `山坡 (shanpo16)`
  - `山坡 (shanpo16)`  --[west]-->  `山坡 (shanpo15)`
  - `山坡 (shanpo15)`  --[west]-->  `山坡 (shanpo14)`
  - `山坡 (shanpo14)`  --[west]-->  `山坡 (shanpo13)`
  - `山坡 (shanpo13)`  --[northwest]-->  `山坡 (shanpo11)`
  - `山坡 (shanpo11)`  --[northwest]-->  `山坡 (shanpo9)`
  - `山坡 (shanpo9)`  --[northdown]-->  `山坡 (shanpo7)`
  - `山坡 (shanpo7)`  --[northeast]-->  `山坡 (shanpo3)`
  - `山坡 (shanpo3)`  --[northeast]-->  `山坡 (shanpo1)`
  - `山坡 (shanpo1)`  --[northeast]-->  `石路 (shilu5)`
  - `石路 (shilu5)`  --[northwest]-->  `石路 (shilu4)`
  - `石路 (shilu4)`  --[northwest]-->  `石路 (shilu2)`
  - `石路 (shilu2)`  --[northeast]-->  `石路 (shilu1)`
  - `石路 (shilu1)`  --[southwest]-->  `石路 (shilu2)`
  - `石路 (shilu2)`  --[south]-->  `石路 (shilu3)`
  - `石路 (shilu3)`  --[southeast]-->  `石路 (shilu4)`
  - `石路 (shilu4)`  --[southeast]-->  `石路 (shilu5)`
  - `石路 (shilu5)`  --[southwest]-->  `山坡 (shanpo1)`
  - `山坡 (shanpo1)`  --[southup]-->  `山坡 (shanpo4)`

### 段落 2
- **起点**: andao1 (暗道)
- **路径**: 孤立节点或已访问。

### 段落 3
- **起点**: andao2 (暗道)
- **路径**: 孤立节点或已访问。

### 段落 4
- **起点**: andao3 (暗道)
- **路径**: 孤立节点或已访问。

### 段落 5
- **起点**: tuxue1 (兔穴)
- **路径**: 孤立节点或已访问。

### 段落 6
- **起点**: tuxue2 (兔穴)
- **路径**: 孤立节点或已访问。

### 段落 7
- **起点**: tuxue3 (兔穴)
- **路径**: 孤立节点或已访问。

