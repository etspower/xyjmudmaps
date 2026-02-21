# baotou 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    shanlu8["山路 (shanlu8)"]
    midong4["密洞 (midong4)"]
    shanlu5["山路 (shanlu5)"]
    midong3["密洞 (midong3)"]
    midong5["密洞 (midong5)"]
    qiandong["前洞 (qiandong)"]
    shanlu1["山路 (shanlu1)"]
    shanlu9["山路 (shanlu9)"]
    shanlu6["山路 (shanlu6)"]
    shanlu3["山路 (shanlu3)"]
    dongwai["洞外 (dongwai)"]
    shanlu2["山路 (shanlu2)"]
    houdong["后洞 (houdong)"]
    midong2["密洞 (midong2)"]
    hukou["虎口 (hukou)"]
    shanlu4["山路 (shanlu4)"]
    shanlu7["山路 (shanlu7)"]
    midong1["密洞 (midong1)"]
    shanlu10["山路 (shanlu10)"]
    nuerguo/greenyard["绿迷宫 (nuerguo/greenyard)"]
    dongwai --"nw"--> hukou
    houdong --"sw"--> qiandong
    hukou --"n"--> qiandong
    hukou --"se"--> dongwai
    midong1 --"down"--> houdong
    midong2 --"down"--> houdong
    midong3 --"down"--> houdong
    midong4 --"down"--> houdong
    midong5 --"down"--> houdong
    nuerguo/greenyard --"【enter】"--> dongwai
    qiandong --"ne"--> houdong
    qiandong --"s"--> hukou
    shanlu1 --"sd"--> shanlu3
    shanlu10 --"nu"--> shanlu9
    shanlu2 --"se"--> shanlu4
    shanlu3 --"nu"--> shanlu1
    shanlu3 --"sd"--> shanlu6
    shanlu4 --"ed"--> shanlu5
    shanlu4 --"nw"--> shanlu2
    shanlu5 --"ed"--> shanlu6
    shanlu5 --"wu"--> shanlu4
    shanlu6 --"nu"--> shanlu3
    shanlu6 --"se"--> shanlu7
    shanlu6 --"wu"--> shanlu5
    shanlu7 --"nw"--> shanlu6
    shanlu7 --"se"--> shanlu8
    shanlu8 --"nw"--> shanlu7
    shanlu8 --"se"--> shanlu9
    shanlu9 --"nw"--> shanlu8
    shanlu9 --"sd"--> shanlu10
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：nuerguo/greenyard （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: nuerguo/greenyard (绿迷宫)
  - `绿迷宫 (nuerguo/greenyard)`  --[【enter】]-->  `洞外 (dongwai)`
  - `洞外 (dongwai)`  --[northwest]-->  `虎口 (hukou)`
  - `虎口 (hukou)`  --[north]-->  `前洞 (qiandong)`
  - `前洞 (qiandong)`  --[northeast]-->  `后洞 (houdong)`

### 段落 2
- **起点**: midong1 (密洞)
- **路径**: 孤立节点或已访问。

### 段落 3
- **起点**: midong2 (密洞)
- **路径**: 孤立节点或已访问。

### 段落 4
- **起点**: midong3 (密洞)
- **路径**: 孤立节点或已访问。

### 段落 5
- **起点**: midong4 (密洞)
- **路径**: 孤立节点或已访问。

### 段落 6
- **起点**: midong5 (密洞)
- **路径**: 孤立节点或已访问。

### 段落 7
- **起点**: shanlu1 (山路)
  - `山路 (shanlu1)`  --[southdown]-->  `山路 (shanlu3)`
  - `山路 (shanlu3)`  --[southdown]-->  `山路 (shanlu6)`
  - `山路 (shanlu6)`  --[southeast]-->  `山路 (shanlu7)`
  - `山路 (shanlu7)`  --[southeast]-->  `山路 (shanlu8)`
  - `山路 (shanlu8)`  --[southeast]-->  `山路 (shanlu9)`
  - `山路 (shanlu9)`  --[southdown]-->  `山路 (shanlu10)`
  - `山路 (shanlu10)`  --[northup]-->  `山路 (shanlu9)`
  - `山路 (shanlu9)`  --[northwest]-->  `山路 (shanlu8)`
  - `山路 (shanlu8)`  --[northwest]-->  `山路 (shanlu7)`
  - `山路 (shanlu7)`  --[northwest]-->  `山路 (shanlu6)`
  - `山路 (shanlu6)`  --[westup]-->  `山路 (shanlu5)`
  - `山路 (shanlu5)`  --[westup]-->  `山路 (shanlu4)`
  - `山路 (shanlu4)`  --[northwest]-->  `山路 (shanlu2)`

