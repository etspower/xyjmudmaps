# qinglong 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    dongshan["东山凹 (dongshan)"]
    dongkou["洞口 (dongkou)"]
    wowang3["卧王室 (wowang3)"]
    shantou["山头 (shantou)"]
    dongting["洞厅 (dongting)"]
    shanlu5["山路 (shanlu5)"]
    jian2["山涧 (jian2)"]
    shanding["山顶 (shanding)"]
    wowang1["卧王室 (wowang1)"]
    tongdao2["通道 (tongdao2)"]
    wowang2["卧王室 (wowang2)"]
    shanlu1["山路 (shanlu1)"]
    jian1["山涧 (jian1)"]
    shanlu6["山路 (shanlu6)"]
    shanlu3["山路 (shanlu3)"]
    shanjian["山涧 (shanjian)"]
    tongdao1["通道 (tongdao1)"]
    shanlu2["山路 (shanlu2)"]
    shanlu4["山路 (shanlu4)"]
    shanlu7["山路 (shanlu7)"]
    dongkou --"n"--> tongdao1
    dongkou --"sw"--> shanding
    dongshan --"se"--> shanjian
    dongshan --"wu"--> shanlu3
    dongting --"se"--> tongdao1
    jian1 --"up"--> shanjian
    jian2 --"up"--> shanjian
    shanding --"ne"--> dongkou
    shanding --"sw"--> shantou
    shanjian --"nw"--> dongshan
    shanjian --"sw"--> shanlu4
    shanlu1 --"nu"--> shantou
    shanlu1 --"se"--> shanlu2
    shanlu2 --"ed"--> shanlu3
    shanlu2 --"nw"--> shanlu1
    shanlu3 --"ed"--> dongshan
    shanlu3 --"wu"--> shanlu2
    shanlu4 --"ne"--> shanjian
    shanlu4 --"se"--> shanlu5
    shanlu5 --"nw"--> shanlu4
    shanlu5 --"sd"--> shanlu6
    shanlu6 --"nu"--> shanlu5
    shanlu6 --"se"--> shanlu7
    shanlu7 --"nw"--> shanlu6
    shantou --"ne"--> shanding
    shantou --"sd"--> shanlu1
    tongdao1 --"e"--> tongdao2
    tongdao1 --"nw"--> dongting
    tongdao1 --"s"--> dongkou
    tongdao2 --"e"--> wowang2
    tongdao2 --"ne"--> wowang1
    tongdao2 --"se"--> wowang3
    tongdao2 --"w"--> tongdao1
    wowang1 --"sw"--> tongdao2
    wowang2 --"w"--> tongdao2
    wowang3 --"nw"--> tongdao2
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：shanjian （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: shanjian (山涧)
  - `山涧 (shanjian)`  --[northwest]-->  `东山凹 (dongshan)`
  - `东山凹 (dongshan)`  --[westup]-->  `山路 (shanlu3)`
  - `山路 (shanlu3)`  --[westup]-->  `山路 (shanlu2)`
  - `山路 (shanlu2)`  --[northwest]-->  `山路 (shanlu1)`
  - `山路 (shanlu1)`  --[northup]-->  `山头 (shantou)`
  - `山头 (shantou)`  --[northeast]-->  `山顶 (shanding)`
  - `山顶 (shanding)`  --[northeast]-->  `洞口 (dongkou)`
  - `洞口 (dongkou)`  --[north]-->  `通道 (tongdao1)`
  - `通道 (tongdao1)`  --[east]-->  `通道 (tongdao2)`
  - `通道 (tongdao2)`  --[east]-->  `卧王室 (wowang2)`
  - `卧王室 (wowang2)`  --[west]-->  `通道 (tongdao2)`
  - `通道 (tongdao2)`  --[northeast]-->  `卧王室 (wowang1)`
  - `卧王室 (wowang1)`  --[southwest]-->  `通道 (tongdao2)`
  - `通道 (tongdao2)`  --[southeast]-->  `卧王室 (wowang3)`
  - `卧王室 (wowang3)`  --[northwest]-->  `通道 (tongdao2)`
  - `通道 (tongdao2)`  --[west]-->  `通道 (tongdao1)`
  - `通道 (tongdao1)`  --[northwest]-->  `洞厅 (dongting)`
  - `洞厅 (dongting)`  --[southeast]-->  `通道 (tongdao1)`
  - `通道 (tongdao1)`  --[south]-->  `洞口 (dongkou)`
  - `洞口 (dongkou)`  --[southwest]-->  `山顶 (shanding)`
  - `山顶 (shanding)`  --[southwest]-->  `山头 (shantou)`
  - `山头 (shantou)`  --[southdown]-->  `山路 (shanlu1)`
  - `山路 (shanlu1)`  --[southeast]-->  `山路 (shanlu2)`
  - `山路 (shanlu2)`  --[eastdown]-->  `山路 (shanlu3)`
  - `山路 (shanlu3)`  --[eastdown]-->  `东山凹 (dongshan)`
  - `东山凹 (dongshan)`  --[southeast]-->  `山涧 (shanjian)`
  - `山涧 (shanjian)`  --[southwest]-->  `山路 (shanlu4)`
  - `山路 (shanlu4)`  --[southeast]-->  `山路 (shanlu5)`
  - `山路 (shanlu5)`  --[southdown]-->  `山路 (shanlu6)`
  - `山路 (shanlu6)`  --[southeast]-->  `山路 (shanlu7)`

### 段落 2
- **起点**: jian1 (山涧)
- **路径**: 孤立节点或已访问。

### 段落 3
- **起点**: jian2 (山涧)
- **路径**: 孤立节点或已访问。

