# dudi 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    shanlu8["山路 (shanlu8)"]
    yidong["一洞门 (yidong)"]
    neigong["内宫 (neigong)"]
    dudi3["毒敌山 (dudi3)"]
    dongkou["洞口 (dongkou)"]
    sandong["三洞门 (sandong)"]
    erdong["二洞门 (erdong)"]
    dongting["洞厅 (dongting)"]
    shanlu5["山路 (shanlu5)"]
    dudi4["毒敌山 (dudi4)"]
    shanlu1["山路 (shanlu1)"]
    shanlu9["山路 (shanlu9)"]
    shanlu6["山路 (shanlu6)"]
    shanlu3["山路 (shanlu3)"]
    dudi2["毒敌山 (dudi2)"]
    shanlu2["山路 (shanlu2)"]
    huating["花亭子 (huating)"]
    shanlu4["山路 (shanlu4)"]
    shanlu7["山路 (shanlu7)"]
    dudi1["毒敌山 (dudi1)"]
    shanlu10["山路 (shanlu10)"]
    dongkou --"enter"--> yidong
    dongkou --"sw"--> dudi2
    dongting --"nw"--> sandong
    dongting --"s"--> huating
    dudi1 --"sw"--> dudi2
    dudi2 --"ne"--> dudi1
    dudi2 --"se"--> dongkou
    dudi2 --"sw"--> dudi3
    dudi3 --"ne"--> dudi2
    dudi3 --"se"--> dudi4
    dudi4 --"nw"--> dudi3
    dudi4 --"sd"--> shanlu1
    erdong --"ne"--> yidong
    huating --"e"--> neigong
    huating --"n"--> dongting
    neigong --"w"--> huating
    sandong --"n"--> erdong
    shanlu1 --"nu"--> dudi4
    shanlu1 --"se"--> shanlu3
    shanlu10 --"ne"--> shanlu8
    shanlu10 --"nw"--> shanlu7
    shanlu2 --"eu"--> shanlu3
    shanlu2 --"se"--> shanlu4
    shanlu3 --"nw"--> shanlu1
    shanlu3 --"wd"--> shanlu2
    shanlu4 --"ed"--> shanlu5
    shanlu4 --"nw"--> shanlu2
    shanlu5 --"sw"--> shanlu7
    shanlu5 --"wu"--> shanlu4
    shanlu6 --"e"--> shanlu7
    shanlu7 --"ne"--> shanlu5
    shanlu7 --"se"--> shanlu10
    shanlu7 --"w"--> shanlu6
    shanlu8 --"e"--> shanlu9
    shanlu8 --"sw"--> shanlu10
    shanlu9 --"w"--> shanlu8
    yidong --"out"--> dongkou
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：dudi1 （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: dudi1 (毒敌山)
  - `毒敌山 (dudi1)`  --[southwest]-->  `毒敌山 (dudi2)`
  - `毒敌山 (dudi2)`  --[southeast]-->  `洞口 (dongkou)`
  - `洞口 (dongkou)`  --[enter]-->  `一洞门 (yidong)`
  - `一洞门 (yidong)`  --[out]-->  `洞口 (dongkou)`
  - `洞口 (dongkou)`  --[southwest]-->  `毒敌山 (dudi2)`
  - `毒敌山 (dudi2)`  --[southwest]-->  `毒敌山 (dudi3)`
  - `毒敌山 (dudi3)`  --[southeast]-->  `毒敌山 (dudi4)`
  - `毒敌山 (dudi4)`  --[southdown]-->  `山路 (shanlu1)`
  - `山路 (shanlu1)`  --[southeast]-->  `山路 (shanlu3)`
  - `山路 (shanlu3)`  --[westdown]-->  `山路 (shanlu2)`
  - `山路 (shanlu2)`  --[southeast]-->  `山路 (shanlu4)`
  - `山路 (shanlu4)`  --[eastdown]-->  `山路 (shanlu5)`
  - `山路 (shanlu5)`  --[southwest]-->  `山路 (shanlu7)`
  - `山路 (shanlu7)`  --[southeast]-->  `山路 (shanlu10)`
  - `山路 (shanlu10)`  --[northeast]-->  `山路 (shanlu8)`
  - `山路 (shanlu8)`  --[east]-->  `山路 (shanlu9)`
  - `山路 (shanlu9)`  --[west]-->  `山路 (shanlu8)`
  - `山路 (shanlu8)`  --[southwest]-->  `山路 (shanlu10)`
  - `山路 (shanlu10)`  --[northwest]-->  `山路 (shanlu7)`
  - `山路 (shanlu7)`  --[west]-->  `山路 (shanlu6)`

### 段落 2
- **起点**: dongting (洞厅)
  - `洞厅 (dongting)`  --[northwest]-->  `三洞门 (sandong)`
  - `三洞门 (sandong)`  --[north]-->  `二洞门 (erdong)`

### 段落 3
- **起点**: huating (花亭子)
  - `花亭子 (huating)`  --[east]-->  `内宫 (neigong)`

