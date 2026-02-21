# nuerguo 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    end["一线天 (end)"]
    start["山路 (start)"]
    townb1["儿女巷西 (townb1)"]
    river["河中 (river)"]
    jieyang["解阳山 (jieyang)"]
    towna2["安乐巷中 (towna2)"]
    juxianan["聚仙庵 (juxianan)"]
    outlet["迷宫出口 (outlet)"]
    towna1["安乐巷西 (towna1)"]
    xiaolu1["小路 (xiaolu1)"]
    townc3["桑花巷东 (townc3)"]
    changbie["长别亭 (changbie)"]
    fronthall["前宫 (fronthall)"]
    greenyard["绿迷宫 (greenyard)"]
    eastriver1["子母河东岸 (eastriver1)"]
    townb2["儿女巷中 (townb2)"]
    eastriver3["子母河东岸 (eastriver3)"]
    map["Unknown (map)"]
    eastriver2["子母河东岸 (eastriver2)"]
    townc1["桑花巷西 (townc1)"]
    maowu["茅屋 (maowu)"]
    annei["庵内 (annei)"]
    xiaolu3["小路 (xiaolu3)"]
    westhall["西侧殿 (westhall)"]
    backhall["后宫 (backhall)"]
    xiaolu4["小路 (xiaolu4)"]
    shanpo["山坡 (shanpo)"]
    xiaolu2["小路 (xiaolu2)"]
    sanchalu["三岔路口 (sanchalu)"]
    townb3["儿女巷东 (townb3)"]
    towna3["安乐巷东 (towna3)"]
    townc2["桑花巷中 (townc2)"]
    easthall["东侧殿 (easthall)"]
    westriver["子母河西岸 (westriver)"]
    entry["王宫大门 (entry)"]
    annei --"out"--> juxianan
    backhall --"n"--> greenyard
    backhall --"s"--> fronthall
    changbie --"ed"--> shanpo
    changbie --"nw"--> end
    changbie --"sd"--> xiaolu4
    easthall --"w"--> fronthall
    eastriver1 --"e"--> start
    eastriver2 --"n"--> eastriver1
    entry --"n"--> fronthall
    entry --"sd"--> towna2
    fronthall --"e"--> easthall
    fronthall --"n"--> backhall
    fronthall --"s"--> entry
    fronthall --"w"--> westhall
    greenyard --"e"--> greenyard
    greenyard --"n"--> greenyard
    greenyard --"nw"--> greenyard
    greenyard --"s"--> greenyard
    greenyard --"sw"--> greenyard
    greenyard --"w"--> greenyard
    jieyang --"n"--> sanchalu
    jieyang --"su"--> juxianan
    jieyang --"w"--> xiaolu1
    juxianan --"nd"--> jieyang
    maowu --"s"--> westriver
    outlet --"wu"--> shanpo
    sanchalu --"e"--> westriver
    sanchalu --"nw"--> townc3
    sanchalu --"s"--> jieyang
    shanpo --"wu"--> changbie
    start --"w"--> eastriver1
    towna1 --"e"--> towna2
    towna1 --"s"--> townb1
    towna2 --"e"--> towna3
    towna2 --"nu"--> entry
    towna2 --"s"--> townb2
    towna2 --"w"--> towna1
    towna3 --"s"--> townb3
    towna3 --"w"--> towna2
    townb1 --"e"--> townb2
    townb1 --"n"--> towna1
    townb1 --"s"--> townc1
    townb2 --"e"--> townb3
    townb2 --"n"--> towna2
    townb2 --"s"--> townc2
    townb2 --"w"--> townb1
    townb3 --"n"--> towna3
    townb3 --"s"--> townc3
    townb3 --"w"--> townb2
    townc1 --"e"--> townc2
    townc1 --"n"--> townb1
    townc2 --"e"--> townc3
    townc2 --"n"--> townb2
    townc2 --"w"--> townc1
    townc3 --"n"--> townb3
    townc3 --"se"--> sanchalu
    townc3 --"w"--> townc2
    westhall --"e"--> fronthall
    westriver --"n"--> maowu
    xiaolu1 --"e"--> jieyang
    xiaolu1 --"wu"--> xiaolu2
    xiaolu2 --"ed"--> xiaolu1
    xiaolu2 --"nd"--> xiaolu3
    xiaolu3 --"nu"--> xiaolu4
    xiaolu3 --"su"--> xiaolu2
    xiaolu4 --"nu"--> changbie
    xiaolu4 --"sd"--> xiaolu3
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：towna1 （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: towna1 (安乐巷西)
  - `安乐巷西 (towna1)`  --[east]-->  `安乐巷中 (towna2)`
  - `安乐巷中 (towna2)`  --[east]-->  `安乐巷东 (towna3)`
  - `安乐巷东 (towna3)`  --[south]-->  `儿女巷东 (townb3)`
  - `儿女巷东 (townb3)`  --[south]-->  `桑花巷东 (townc3)`
  - `桑花巷东 (townc3)`  --[southeast]-->  `三岔路口 (sanchalu)`
  - `三岔路口 (sanchalu)`  --[east]-->  `子母河西岸 (westriver)`
  - `子母河西岸 (westriver)`  --[north]-->  `茅屋 (maowu)`

### 段落 2
- **起点**: annei (庵内)
  - `庵内 (annei)`  --[out]-->  `聚仙庵 (juxianan)`
  - `聚仙庵 (juxianan)`  --[northdown]-->  `解阳山 (jieyang)`
  - `解阳山 (jieyang)`  --[west]-->  `小路 (xiaolu1)`
  - `小路 (xiaolu1)`  --[westup]-->  `小路 (xiaolu2)`
  - `小路 (xiaolu2)`  --[northdown]-->  `小路 (xiaolu3)`
  - `小路 (xiaolu3)`  --[northup]-->  `小路 (xiaolu4)`
  - `小路 (xiaolu4)`  --[northup]-->  `长别亭 (changbie)`
  - `长别亭 (changbie)`  --[eastdown]-->  `山坡 (shanpo)`
  - `山坡 (shanpo)`  --[westup]-->  `长别亭 (changbie)`
  - `长别亭 (changbie)`  --[northwest]-->  `一线天 (end)`

### 段落 3
- **起点**: backhall (后宫)
  - `后宫 (backhall)`  --[north]-->  `绿迷宫 (greenyard)`

### 段落 4
- **起点**: easthall (东侧殿)
  - `东侧殿 (easthall)`  --[west]-->  `前宫 (fronthall)`
  - `前宫 (fronthall)`  --[south]-->  `王宫大门 (entry)`
  - `王宫大门 (entry)`  --[north]-->  `前宫 (fronthall)`
  - `前宫 (fronthall)`  --[west]-->  `西侧殿 (westhall)`
  - `西侧殿 (westhall)`  --[east]-->  `前宫 (fronthall)`
  - `前宫 (fronthall)`  --[south]-->  `王宫大门 (entry)`
  - `王宫大门 (entry)`  --[southdown]-->  `安乐巷中 (towna2)`
  - `安乐巷中 (towna2)`  --[south]-->  `儿女巷中 (townb2)`
  - `儿女巷中 (townb2)`  --[south]-->  `桑花巷中 (townc2)`
  - `桑花巷中 (townc2)`  --[west]-->  `桑花巷西 (townc1)`
  - `桑花巷西 (townc1)`  --[north]-->  `儿女巷西 (townb1)`

### 段落 5
- **起点**: eastriver1 (子母河东岸)
  - `子母河东岸 (eastriver1)`  --[east]-->  `山路 (start)`

### 段落 6
- **起点**: eastriver2 (子母河东岸)
- **路径**: 孤立节点或已访问。

### 段落 7
- **起点**: eastriver3 (子母河东岸)
- **路径**: 孤立节点或已访问。

### 段落 8
- **起点**: map (Unknown)
- **路径**: 孤立节点或已访问。

### 段落 9
- **起点**: outlet (迷宫出口)
- **路径**: 孤立节点或已访问。

### 段落 10
- **起点**: river (河中)
- **路径**: 孤立节点或已访问。

