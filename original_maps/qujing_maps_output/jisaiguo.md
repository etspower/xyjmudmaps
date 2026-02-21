# jisaiguo 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    tower9["琉璃塔九层 (tower9)"]
    tower6["琉璃塔六层 (tower6)"]
    tower8["琉璃塔八层 (tower8)"]
    tower5["琉璃塔五层 (tower5)"]
    eastmarket["东市 (eastmarket)"]
    west4["金光寺西街 (west4)"]
    east4["金光寺东街 (east4)"]
    tower1["琉璃塔一层 (tower1)"]
    pingxi1["平西大路 (pingxi1)"]
    tower10["琉璃塔十层 (tower10)"]
    inner3["后院 (inner3)"]
    to-baoxiang4["山路 (to-baoxiang4)"]
    westgate["祭赛国西门 (westgate)"]
    tower4["琉璃塔四层 (tower4)"]
    tower7["琉璃塔七层 (tower7)"]
    zai["斋室 (zai)"]
    eastgate["祭赛国东门 (eastgate)"]
    east1["金光寺东街 (east1)"]
    west1["金光寺西街 (west1)"]
    crosswest["路口 (crosswest)"]
    tower3["琉璃塔三层 (tower3)"]
    westmarket["西市 (westmarket)"]
    baodian["大雄宝殿 (baodian)"]
    silver["银器铺 (silver)"]
    inner1["大院 (inner1)"]
    to-baoxiang3["山路 (to-baoxiang3)"]
    xiang["香堂 (xiang)"]
    east3["金光寺东街 (east3)"]
    to-baoxiang2["土路 (to-baoxiang2)"]
    wufeng["五凤楼 (wufeng)"]
    tower11["琉璃塔十一层 (tower11)"]
    centermarket["中市 (centermarket)"]
    tower13["琉璃塔十三层 (tower13)"]
    to-baoxiang1["土路 (to-baoxiang1)"]
    cha["茶室 (cha)"]
    west2["金光寺西街 (west2)"]
    yunqi["云霁台 (yunqi)"]
    tower12["琉璃塔十二层 (tower12)"]
    west3["金光寺西街 (west3)"]
    east2["金光寺东街 (east2)"]
    to-baoxiang5["山路 (to-baoxiang5)"]
    yaopu["药铺 (yaopu)"]
    inner2["中院 (inner2)"]
    south1["金光寺南街 (south1)"]
    crosseast["路口 (crosseast)"]
    bamboo["南湾竹屋 (bamboo)"]
    restaurant["羊肉店 (restaurant)"]
    tower2["琉璃塔二层 (tower2)"]
    jing["经堂 (jing)"]
    south2["金光寺南街 (south2)"]
    pingxi["平西大路 (pingxi)"]
    gate["金光寺 (gate)"]
    baodian --"sd"--> inner3
    centermarket --"e"--> eastmarket
    centermarket --"nu"--> yunqi
    centermarket --"s"--> restaurant
    crosseast --"e"--> eastgate
    crosseast --"s"--> east1
    crosswest --"e"--> westmarket
    crosswest --"s"--> west1
    east1 --"s"--> east2
    east2 --"s"--> east3
    east3 --"s"--> east4
    east4 --"w"--> south2
    eastgate --"e"--> to-baoxiang1
    eastgate --"w"--> crosseast
    eastmarket --"e"--> crosseast
    eastmarket --"s"--> bamboo
    gate --"e"--> south2
    gate --"w"--> south1
    inner1 --"s"--> gate
    inner2 --"e"--> jing
    inner2 --"s"--> inner1
    inner2 --"w"--> xiang
    inner3 --"e"--> zai
    inner3 --"s"--> inner2
    inner3 --"w"--> cha
    pingxi --"w"--> pingxi1
    south1 --"e"--> gate
    south2 --"e"--> east4
    to-baoxiang1 --"ne"--> to-baoxiang2
    to-baoxiang2 --"e"--> to-baoxiang3
    to-baoxiang3 --"eu"--> to-baoxiang4
    to-baoxiang4 --"se"--> to-baoxiang5
    tower10 --"up"--> tower11
    tower11 --"up"--> tower12
    tower12 --"up"--> tower13
    tower2 --"down"--> tower1
    tower3 --"up"--> tower4
    tower4 --"up"--> tower5
    tower5 --"up"--> tower6
    tower6 --"up"--> tower7
    tower7 --"up"--> tower8
    tower8 --"up"--> tower9
    tower9 --"up"--> tower10
    west1 --"s"--> west2
    west2 --"s"--> west3
    west3 --"s"--> west4
    west4 --"e"--> south1
    westgate --"e"--> crosswest
    westmarket --"e"--> centermarket
    westmarket --"n"--> yaopu
    westmarket --"s"--> silver
    yunqi --"n"--> wufeng
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：east1 （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: east1 (金光寺东街)
  - `金光寺东街 (east1)`  --[south]-->  `金光寺东街 (east2)`
  - `金光寺东街 (east2)`  --[south]-->  `金光寺东街 (east3)`
  - `金光寺东街 (east3)`  --[south]-->  `金光寺东街 (east4)`
  - `金光寺东街 (east4)`  --[west]-->  `金光寺南街 (south2)`

### 段落 2
- **起点**: bamboo (南湾竹屋)
- **路径**: 孤立节点或已访问。

### 段落 3
- **起点**: baodian (大雄宝殿)
  - `大雄宝殿 (baodian)`  --[southdown]-->  `后院 (inner3)`
  - `后院 (inner3)`  --[east]-->  `斋室 (zai)`

### 段落 4
- **起点**: centermarket (中市)
  - `中市 (centermarket)`  --[east]-->  `东市 (eastmarket)`
  - `东市 (eastmarket)`  --[east]-->  `路口 (crosseast)`
  - `路口 (crosseast)`  --[east]-->  `祭赛国东门 (eastgate)`
  - `祭赛国东门 (eastgate)`  --[east]-->  `土路 (to-baoxiang1)`
  - `土路 (to-baoxiang1)`  --[northeast]-->  `土路 (to-baoxiang2)`
  - `土路 (to-baoxiang2)`  --[east]-->  `山路 (to-baoxiang3)`
  - `山路 (to-baoxiang3)`  --[eastup]-->  `山路 (to-baoxiang4)`
  - `山路 (to-baoxiang4)`  --[southeast]-->  `山路 (to-baoxiang5)`

### 段落 5
- **起点**: cha (茶室)
- **路径**: 孤立节点或已访问。

### 段落 6
- **起点**: crosswest (路口)
  - `路口 (crosswest)`  --[east]-->  `西市 (westmarket)`
  - `西市 (westmarket)`  --[north]-->  `药铺 (yaopu)`

### 段落 7
- **起点**: gate (金光寺)
  - `金光寺 (gate)`  --[west]-->  `金光寺南街 (south1)`

### 段落 8
- **起点**: inner1 (大院)
- **路径**: 孤立节点或已访问。

### 段落 9
- **起点**: inner2 (中院)
  - `中院 (inner2)`  --[east]-->  `经堂 (jing)`

### 段落 10
- **起点**: pingxi (平西大路)
  - `平西大路 (pingxi)`  --[west]-->  `平西大路 (pingxi1)`

### 段落 11
- **起点**: restaurant (羊肉店)
- **路径**: 孤立节点或已访问。

### 段落 12
- **起点**: silver (银器铺)
- **路径**: 孤立节点或已访问。

### 段落 13
- **起点**: tower1 (琉璃塔一层)
- **路径**: 孤立节点或已访问。

### 段落 14
- **起点**: tower10 (琉璃塔十层)
  - `琉璃塔十层 (tower10)`  --[up]-->  `琉璃塔十一层 (tower11)`
  - `琉璃塔十一层 (tower11)`  --[up]-->  `琉璃塔十二层 (tower12)`
  - `琉璃塔十二层 (tower12)`  --[up]-->  `琉璃塔十三层 (tower13)`

### 段落 15
- **起点**: tower2 (琉璃塔二层)
- **路径**: 孤立节点或已访问。

### 段落 16
- **起点**: tower3 (琉璃塔三层)
  - `琉璃塔三层 (tower3)`  --[up]-->  `琉璃塔四层 (tower4)`
  - `琉璃塔四层 (tower4)`  --[up]-->  `琉璃塔五层 (tower5)`
  - `琉璃塔五层 (tower5)`  --[up]-->  `琉璃塔六层 (tower6)`
  - `琉璃塔六层 (tower6)`  --[up]-->  `琉璃塔七层 (tower7)`
  - `琉璃塔七层 (tower7)`  --[up]-->  `琉璃塔八层 (tower8)`
  - `琉璃塔八层 (tower8)`  --[up]-->  `琉璃塔九层 (tower9)`

### 段落 17
- **起点**: west1 (金光寺西街)
  - `金光寺西街 (west1)`  --[south]-->  `金光寺西街 (west2)`
  - `金光寺西街 (west2)`  --[south]-->  `金光寺西街 (west3)`
  - `金光寺西街 (west3)`  --[south]-->  `金光寺西街 (west4)`

### 段落 18
- **起点**: westgate (祭赛国西门)
  - `祭赛国西门 (westgate)`  --[east]-->  `路口 (crosswest)`
  - `路口 (crosswest)`  --[east]-->  `西市 (westmarket)`
  - `西市 (westmarket)`  --[east]-->  `中市 (centermarket)`
  - `中市 (centermarket)`  --[northup]-->  `云霁台 (yunqi)`
  - `云霁台 (yunqi)`  --[north]-->  `五凤楼 (wufeng)`

### 段落 19
- **起点**: xiang (香堂)
- **路径**: 孤立节点或已访问。

