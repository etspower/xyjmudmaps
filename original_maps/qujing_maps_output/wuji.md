# wuji 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    piandian["前殿 (piandian)"]
    rxg["蕊祥宫 (rxg)"]
    hzm["后宰门 (hzm)"]
    street2["官道 (street2)"]
    shandao5["山道 (shandao5)"]
    shufang["书房 (shufang)"]
    temple["宝林寺 (temple)"]
    road1["山路 (road1)"]
    palace["昭泽殿 (palace)"]
    shandao1["山道 (shandao1)"]
    backyard["后院 (backyard)"]
    huilang2["白玉回廊 (huilang2)"]
    bedroom["寝宫 (bedroom)"]
    yuhua["御花园 (yuhua)"]
    up["二楼客房 (up)"]
    nstreet["乾元街 (nstreet)"]
    street1["山脚 (street1)"]
    eastgate["东门 (eastgate)"]
    shuijing["水晶宫 (shuijing)"]
    stable["马槽 (stable)"]
    zym["正阳门 (zym)"]
    road3["山路 (road3)"]
    wall["宫墙外围 (wall)"]
    house["太子府 (house)"]
    jxt["锦香亭 (jxt)"]
    road7["山路 (road7)"]
    fruit["四季水果店 (fruit)"]
    huilang["白玉回廊 (huilang)"]
    garden["后院 (garden)"]
    shandao2["山道 (shandao2)"]
    shandao3["山道 (shandao3)"]
    road2["山路 (road2)"]
    road6["山路 (road6)"]
    ziyun["紫云宫 (ziyun)"]
    qiyutan["祈雨坛 (qiyutan)"]
    well["井底 (well)"]
    shandao4["山道 (shandao4)"]
    road4["山路 (road4)"]
    square["乾坤广场 (square)"]
    westroom["西厢房 (westroom)"]
    estreet["坤元街 (estreet)"]
    estreet2["坤元街 (estreet2)"]
    wall2["宫墙外围 (wall2)"]
    eastroom["东厢房 (eastroom)"]
    nstreet2["乾元街 (nstreet2)"]
    hilltop["山顶 (hilltop)"]
    wall3["宫墙外围 (wall3)"]
    road5["山路 (road5)"]
    zheng["大雄宝殿 (zheng)"]
    kezhan["坤元客栈 (kezhan)"]
    eastgate --"w"--> estreet
    eastroom --"w"--> zheng
    estreet --"e"--> eastgate
    estreet --"s"--> fruit
    estreet2 --"e"--> estreet
    estreet2 --"s"--> kezhan
    garden --"e"--> stable
    garden --"n"--> shufang
    garden --"s"--> bedroom
    house --"e"--> garden
    house --"ne"--> shufang
    huilang --"n"--> huilang2
    huilang --"s"--> palace
    huilang2 --"s"--> huilang
    huilang2 --"w"--> ziyun
    hzm --"s"--> wall
    jxt --"e"--> huilang
    jxt --"n"--> qiyutan
    kezhan --"n"--> estreet2
    nstreet --"n"--> nstreet2
    nstreet2 --"e"--> house
    nstreet2 --"n"--> zym
    palace --"s"--> zym
    piandian --"n"--> zheng
    road2 --"wu"--> road3
    road3 --"ed"--> road2
    road4 --"nw"--> temple
    road4 --"w"--> road5
    road5 --"e"--> road4
    road5 --"n"--> temple
    road5 --"wd"--> road6
    road6 --"eu"--> road5
    road7 --"wd"--> street1
    shandao1 --"sw"--> shandao2
    shandao2 --"sw"--> street1
    shandao3 --"ne"--> street1
    shandao4 --"sw"--> shandao5
    shandao5 --"ne"--> shandao4
    shufang --"sw"--> house
    shuijing --"e"--> shuijing
    shuijing --"n"--> shuijing
    shuijing --"s"--> shuijing
    shuijing --"up"--> well
    shuijing --"w"--> shuijing
    square --"n"--> nstreet
    street1 --"eu"--> road7
    street1 --"sw"--> shandao3
    street1 --"w"--> street2
    street2 --"w"--> eastgate
    temple --"enter"--> piandian
    temple --"s"--> road5
    up --"down"--> kezhan
    wall --"e"--> wall2
    wall2 --"e"--> wall3
    wall3 --"e"--> zym
    well --"down"--> shuijing
    well --"up"--> yuhua
    westroom --"【sleep】"--> westroom
    zheng --"s"--> piandian
    zheng --"w"--> westroom
    zym --"n"--> palace
    zym --"w"--> wall3
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：square （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: square (乾坤广场)
  - `乾坤广场 (square)`  --[north]-->  `乾元街 (nstreet)`
  - `乾元街 (nstreet)`  --[north]-->  `乾元街 (nstreet2)`
  - `乾元街 (nstreet2)`  --[east]-->  `太子府 (house)`
  - `太子府 (house)`  --[east]-->  `后院 (garden)`
  - `后院 (garden)`  --[east]-->  `马槽 (stable)`

### 段落 2
- **起点**: backyard (后院)
- **路径**: 孤立节点或已访问。

### 段落 3
- **起点**: bedroom (寝宫)
- **路径**: 孤立节点或已访问。

### 段落 4
- **起点**: eastgate (东门)
  - `东门 (eastgate)`  --[west]-->  `坤元街 (estreet)`
  - `坤元街 (estreet)`  --[south]-->  `四季水果店 (fruit)`

### 段落 5
- **起点**: eastroom (东厢房)
  - `东厢房 (eastroom)`  --[west]-->  `大雄宝殿 (zheng)`
  - `大雄宝殿 (zheng)`  --[south]-->  `前殿 (piandian)`
  - `前殿 (piandian)`  --[north]-->  `大雄宝殿 (zheng)`
  - `大雄宝殿 (zheng)`  --[west]-->  `西厢房 (westroom)`

### 段落 6
- **起点**: estreet2 (坤元街)
  - `坤元街 (estreet2)`  --[south]-->  `坤元客栈 (kezhan)`

### 段落 7
- **起点**: hilltop (山顶)
- **路径**: 孤立节点或已访问。

### 段落 8
- **起点**: huilang (白玉回廊)
  - `白玉回廊 (huilang)`  --[north]-->  `白玉回廊 (huilang2)`
  - `白玉回廊 (huilang2)`  --[west]-->  `紫云宫 (ziyun)`

### 段落 9
- **起点**: hzm (后宰门)
  - `后宰门 (hzm)`  --[south]-->  `宫墙外围 (wall)`
  - `宫墙外围 (wall)`  --[east]-->  `宫墙外围 (wall2)`
  - `宫墙外围 (wall2)`  --[east]-->  `宫墙外围 (wall3)`
  - `宫墙外围 (wall3)`  --[east]-->  `正阳门 (zym)`
  - `正阳门 (zym)`  --[north]-->  `昭泽殿 (palace)`

### 段落 10
- **起点**: jxt (锦香亭)
  - `锦香亭 (jxt)`  --[north]-->  `祈雨坛 (qiyutan)`

### 段落 11
- **起点**: road1 (山路)
- **路径**: 孤立节点或已访问。

### 段落 12
- **起点**: road2 (山路)
  - `山路 (road2)`  --[westup]-->  `山路 (road3)`

### 段落 13
- **起点**: road4 (山路)
  - `山路 (road4)`  --[northwest]-->  `宝林寺 (temple)`
  - `宝林寺 (temple)`  --[south]-->  `山路 (road5)`
  - `山路 (road5)`  --[westdown]-->  `山路 (road6)`

### 段落 14
- **起点**: road7 (山路)
  - `山路 (road7)`  --[westdown]-->  `山脚 (street1)`
  - `山脚 (street1)`  --[southwest]-->  `山道 (shandao3)`
  - `山道 (shandao3)`  --[northeast]-->  `山脚 (street1)`
  - `山脚 (street1)`  --[west]-->  `官道 (street2)`

### 段落 15
- **起点**: rxg (蕊祥宫)
- **路径**: 孤立节点或已访问。

### 段落 16
- **起点**: shandao1 (山道)
  - `山道 (shandao1)`  --[southwest]-->  `山道 (shandao2)`

### 段落 17
- **起点**: shandao4 (山道)
  - `山道 (shandao4)`  --[southwest]-->  `山道 (shandao5)`

### 段落 18
- **起点**: shufang (书房)
- **路径**: 孤立节点或已访问。

### 段落 19
- **起点**: shuijing (水晶宫)
  - `水晶宫 (shuijing)`  --[up]-->  `井底 (well)`
  - `井底 (well)`  --[up]-->  `御花园 (yuhua)`

### 段落 20
- **起点**: up (二楼客房)
- **路径**: 孤立节点或已访问。

