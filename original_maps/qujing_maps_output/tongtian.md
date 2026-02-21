# tongtian 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    minju4["民居 (minju4)"]
    hexi6["河西 (hexi6)"]
    huashen["Unknown (huashen)"]
    bing4["冰道 (bing4)"]
    minju6["民居 (minju6)"]
    hedong5["河东 (hedong5)"]
    minju2["民居 (minju2)"]
    bing1["冰道 (bing1)"]
    hedong6["河东 (hedong6)"]
    hedong4["河东 (hedong4)"]
    hexi4["河西 (hexi4)"]
    hexi3["河西 (hexi3)"]
    minju1["民居 (minju1)"]
    xiaolu1["小路 (xiaolu1)"]
    hedong1["河东 (hedong1)"]
    chen3["陈家庄 (chen3)"]
    bing3["冰道 (bing3)"]
    minju5["民居 (minju5)"]
    hedong3["河东 (hedong3)"]
    hedi["河底 (hedi)"]
    hexi2["河西 (hexi2)"]
    chen1["陈家庄 (chen1)"]
    hedong2["河东 (hedong2)"]
    xiaolu3["小路 (xiaolu3)"]
    minju3["民居 (minju3)"]
    hexi5["河西 (hexi5)"]
    chen2["陈家庄 (chen2)"]
    bing2["冰道 (bing2)"]
    xiaolu4["小路 (xiaolu4)"]
    xiaolu2["小路 (xiaolu2)"]
    hexi1["河西 (hexi1)"]
    bing1 --"e"--> bing2
    bing1 --"s"--> bing3
    bing1 --"w"--> hexi3
    bing2 --"e"--> hedong2
    bing2 --"s"--> bing4
    bing2 --"w"--> bing1
    bing3 --"e"--> bing4
    bing3 --"n"--> bing1
    bing3 --"w"--> hexi4
    bing4 --"e"--> hedong3
    bing4 --"n"--> bing2
    bing4 --"w"--> bing3
    chen1 --"e"--> chen2
    chen1 --"n"--> minju1
    chen1 --"s"--> chen3
    chen1 --"w"--> minju4
    chen2 --"ne"--> minju3
    chen2 --"nw"--> minju2
    chen2 --"se"--> xiaolu3
    chen2 --"w"--> chen1
    chen3 --"e"--> minju5
    chen3 --"n"--> chen1
    chen3 --"se"--> minju6
    chen3 --"w"--> xiaolu2
    hedi --"up"--> bing2
    hedong1 --"s"--> hedong2
    hedong2 --"n"--> hedong1
    hedong2 --"s"--> hedong3
    hedong2 --"w"--> bing2
    hedong3 --"n"--> hedong2
    hedong3 --"s"--> hedong4
    hedong3 --"w"--> bing4
    hedong4 --"e"--> xiaolu4
    hedong4 --"n"--> hedong3
    hedong4 --"s"--> hedong5
    hedong5 --"n"--> hedong4
    hedong5 --"s"--> hedong6
    hedong6 --"n"--> hedong5
    hexi1 --"s"--> hexi2
    hexi2 --"n"--> hexi1
    hexi2 --"nw"--> xiaolu1
    hexi2 --"s"--> hexi3
    hexi3 --"e"--> bing1
    hexi3 --"n"--> hexi2
    hexi3 --"s"--> hexi4
    hexi4 --"e"--> bing3
    hexi4 --"n"--> hexi3
    hexi4 --"s"--> hexi5
    hexi5 --"n"--> hexi4
    hexi5 --"s"--> hexi6
    hexi6 --"n"--> hexi5
    minju1 --"out"--> chen1
    minju2 --"out"--> chen2
    minju3 --"out"--> chen2
    minju4 --"out"--> chen1
    minju5 --"out"--> chen3
    minju6 --"out"--> chen3
    xiaolu1 --"se"--> hexi2
    xiaolu2 --"e"--> chen3
    xiaolu2 --"sw"--> xiaolu4
    xiaolu3 --"nw"--> chen2
    xiaolu4 --"ne"--> xiaolu2
    xiaolu4 --"w"--> hedong4
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：hedong1 （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: hedong1 (河东)
  - `河东 (hedong1)`  --[south]-->  `河东 (hedong2)`
  - `河东 (hedong2)`  --[south]-->  `河东 (hedong3)`
  - `河东 (hedong3)`  --[south]-->  `河东 (hedong4)`
  - `河东 (hedong4)`  --[east]-->  `小路 (xiaolu4)`
  - `小路 (xiaolu4)`  --[northeast]-->  `小路 (xiaolu2)`
  - `小路 (xiaolu2)`  --[east]-->  `陈家庄 (chen3)`
  - `陈家庄 (chen3)`  --[east]-->  `民居 (minju5)`
  - `民居 (minju5)`  --[out]-->  `陈家庄 (chen3)`
  - `陈家庄 (chen3)`  --[north]-->  `陈家庄 (chen1)`
  - `陈家庄 (chen1)`  --[east]-->  `陈家庄 (chen2)`
  - `陈家庄 (chen2)`  --[northeast]-->  `民居 (minju3)`
  - `民居 (minju3)`  --[out]-->  `陈家庄 (chen2)`
  - `陈家庄 (chen2)`  --[northwest]-->  `民居 (minju2)`
  - `民居 (minju2)`  --[out]-->  `陈家庄 (chen2)`
  - `陈家庄 (chen2)`  --[southeast]-->  `小路 (xiaolu3)`
  - `小路 (xiaolu3)`  --[northwest]-->  `陈家庄 (chen2)`
  - `陈家庄 (chen2)`  --[west]-->  `陈家庄 (chen1)`
  - `陈家庄 (chen1)`  --[north]-->  `民居 (minju1)`
  - `民居 (minju1)`  --[out]-->  `陈家庄 (chen1)`
  - `陈家庄 (chen1)`  --[west]-->  `民居 (minju4)`
  - `民居 (minju4)`  --[out]-->  `陈家庄 (chen1)`
  - `陈家庄 (chen1)`  --[south]-->  `陈家庄 (chen3)`
  - `陈家庄 (chen3)`  --[southeast]-->  `民居 (minju6)`
  - `民居 (minju6)`  --[out]-->  `陈家庄 (chen3)`
  - `陈家庄 (chen3)`  --[west]-->  `小路 (xiaolu2)`
  - `小路 (xiaolu2)`  --[southwest]-->  `小路 (xiaolu4)`
  - `小路 (xiaolu4)`  --[west]-->  `河东 (hedong4)`
  - `河东 (hedong4)`  --[south]-->  `河东 (hedong5)`
  - `河东 (hedong5)`  --[south]-->  `河东 (hedong6)`
  - `河东 (hedong6)`  --[north]-->  `河东 (hedong5)`
  - `河东 (hedong5)`  --[north]-->  `河东 (hedong4)`
  - `河东 (hedong4)`  --[north]-->  `河东 (hedong3)`
  - `河东 (hedong3)`  --[west]-->  `冰道 (bing4)`
  - `冰道 (bing4)`  --[north]-->  `冰道 (bing2)`
  - `冰道 (bing2)`  --[west]-->  `冰道 (bing1)`
  - `冰道 (bing1)`  --[south]-->  `冰道 (bing3)`
  - `冰道 (bing3)`  --[west]-->  `河西 (hexi4)`
  - `河西 (hexi4)`  --[north]-->  `河西 (hexi3)`
  - `河西 (hexi3)`  --[north]-->  `河西 (hexi2)`
  - `河西 (hexi2)`  --[north]-->  `河西 (hexi1)`
  - `河西 (hexi1)`  --[south]-->  `河西 (hexi2)`
  - `河西 (hexi2)`  --[northwest]-->  `小路 (xiaolu1)`
  - `小路 (xiaolu1)`  --[southeast]-->  `河西 (hexi2)`
  - `河西 (hexi2)`  --[south]-->  `河西 (hexi3)`
  - `河西 (hexi3)`  --[south]-->  `河西 (hexi4)`
  - `河西 (hexi4)`  --[south]-->  `河西 (hexi5)`
  - `河西 (hexi5)`  --[south]-->  `河西 (hexi6)`

### 段落 2
- **起点**: hedi (河底)
- **路径**: 孤立节点或已访问。

### 段落 3
- **起点**: huashen (Unknown)
- **路径**: 孤立节点或已访问。

