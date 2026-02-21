# firemount 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    cuiyun5["翠云山 (cuiyun5)"]
    cuiyun4["翠云山 (cuiyun4)"]
    huoyan["火焰山 (huoyan)"]
    shalu["砂砾径 (shalu)"]
    luzhou3["沙漠绿洲 (luzhou3)"]
    shimen["石洞门 (shimen)"]
    dongnei["洞内 (dongnei)"]
    dongkou["芭蕉洞口 (dongkou)"]
    cuiyun1["翠云山 (cuiyun1)"]
    qujinglu["取经路 (qujinglu)"]
    shanbian["山边 (shanbian)"]
    hongyan["红岩潭 (hongyan)"]
    wuming["无名小山 (wuming)"]
    luzhou2["沙漠绿洲 (luzhou2)"]
    cuiyun2["翠云山 (cuiyun2)"]
    wuming1["无名小路 (wuming1)"]
    shalu2["砂砾径 (shalu2)"]
    south3["山脚 (south3)"]
    shanwai["山外小路 (shanwai)"]
    wuming2["无名小路 (wuming2)"]
    hongse["红色庄院 (hongse)"]
    wuming3["无名小路 (wuming3)"]
    luzhou["沙漠绿洲 (luzhou)"]
    xiaodian["小店 (xiaodian)"]
    nofire["火焰山 (nofire)"]
    south1["小山南坡 (south1)"]
    south2["小山南坡 (south2)"]
    wuming4["无名小路 (wuming4)"]
    xiaomiao["土地庙 (xiaomiao)"]
    cuiyun3["翠云山 (cuiyun3)"]
    cuiyun1 --"e"--> dongkou
    cuiyun1 --"nd"--> cuiyun2
    cuiyun2 --"ed"--> cuiyun3
    cuiyun2 --"su"--> cuiyun1
    cuiyun3 --"nd"--> cuiyun4
    cuiyun3 --"wu"--> cuiyun2
    cuiyun4 --"ed"--> cuiyun5
    cuiyun4 --"su"--> cuiyun3
    cuiyun5 --"n"--> south3
    cuiyun5 --"wu"--> cuiyun4
    dongkou --"e"--> shimen
    dongkou --"w"--> cuiyun1
    dongnei --"out"--> shimen
    huoyan --"ed"--> huoyan
    huoyan --"nu"--> huoyan
    huoyan --"su"--> huoyan
    huoyan --"wd"--> huoyan
    luzhou --"e"--> luzhou2
    luzhou --"w"--> shalu2
    luzhou2 --"e"--> luzhou3
    luzhou2 --"n"--> xiaodian
    luzhou2 --"s"--> hongse
    luzhou2 --"w"--> luzhou
    luzhou3 --"se"--> qujinglu
    luzhou3 --"w"--> luzhou2
    nofire --"ed"--> shanbian
    nofire --"nw"--> shanwai
    qujinglu --"nw"--> luzhou3
    shalu --"e"--> shalu2
    shalu --"sw"--> wuming1
    shalu --"wu"--> shanbian
    shalu2 --"e"--> luzhou
    shalu2 --"w"--> shalu
    shanbian --"ed"--> shalu
    shanwai --"nd"--> hongyan
    shanwai --"se"--> huoyan
    shimen --"w"--> dongkou
    south1 --"nu"--> wuming
    south1 --"sd"--> south2
    south2 --"nu"--> south1
    south2 --"sd"--> south3
    south2 --"se"--> xiaomiao
    south3 --"ne"--> xiaomiao
    south3 --"nu"--> south2
    south3 --"s"--> cuiyun5
    wuming --"ed"--> wuming4
    wuming --"sd"--> south1
    wuming1 --"ne"--> shalu
    wuming1 --"sw"--> wuming2
    wuming2 --"ne"--> wuming1
    wuming2 --"su"--> wuming3
    wuming3 --"nd"--> wuming2
    wuming3 --"su"--> wuming4
    wuming4 --"nd"--> wuming3
    wuming4 --"wu"--> wuming
    xiaodian --"s"--> luzhou2
    xiaomiao --"nw"--> south2
    xiaomiao --"sw"--> south3
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：cuiyun1 （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: cuiyun1 (翠云山)
  - `翠云山 (cuiyun1)`  --[east]-->  `芭蕉洞口 (dongkou)`
  - `芭蕉洞口 (dongkou)`  --[east]-->  `石洞门 (shimen)`
  - `石洞门 (shimen)`  --[west]-->  `芭蕉洞口 (dongkou)`
  - `芭蕉洞口 (dongkou)`  --[west]-->  `翠云山 (cuiyun1)`
  - `翠云山 (cuiyun1)`  --[northdown]-->  `翠云山 (cuiyun2)`
  - `翠云山 (cuiyun2)`  --[eastdown]-->  `翠云山 (cuiyun3)`
  - `翠云山 (cuiyun3)`  --[northdown]-->  `翠云山 (cuiyun4)`
  - `翠云山 (cuiyun4)`  --[eastdown]-->  `翠云山 (cuiyun5)`
  - `翠云山 (cuiyun5)`  --[north]-->  `山脚 (south3)`
  - `山脚 (south3)`  --[northeast]-->  `土地庙 (xiaomiao)`
  - `土地庙 (xiaomiao)`  --[northwest]-->  `小山南坡 (south2)`
  - `小山南坡 (south2)`  --[northup]-->  `小山南坡 (south1)`
  - `小山南坡 (south1)`  --[northup]-->  `无名小山 (wuming)`
  - `无名小山 (wuming)`  --[eastdown]-->  `无名小路 (wuming4)`
  - `无名小路 (wuming4)`  --[northdown]-->  `无名小路 (wuming3)`
  - `无名小路 (wuming3)`  --[northdown]-->  `无名小路 (wuming2)`
  - `无名小路 (wuming2)`  --[northeast]-->  `无名小路 (wuming1)`
  - `无名小路 (wuming1)`  --[northeast]-->  `砂砾径 (shalu)`
  - `砂砾径 (shalu)`  --[east]-->  `砂砾径 (shalu2)`
  - `砂砾径 (shalu2)`  --[east]-->  `沙漠绿洲 (luzhou)`
  - `沙漠绿洲 (luzhou)`  --[east]-->  `沙漠绿洲 (luzhou2)`
  - `沙漠绿洲 (luzhou2)`  --[east]-->  `沙漠绿洲 (luzhou3)`
  - `沙漠绿洲 (luzhou3)`  --[southeast]-->  `取经路 (qujinglu)`
  - `取经路 (qujinglu)`  --[northwest]-->  `沙漠绿洲 (luzhou3)`
  - `沙漠绿洲 (luzhou3)`  --[west]-->  `沙漠绿洲 (luzhou2)`
  - `沙漠绿洲 (luzhou2)`  --[north]-->  `小店 (xiaodian)`
  - `小店 (xiaodian)`  --[south]-->  `沙漠绿洲 (luzhou2)`
  - `沙漠绿洲 (luzhou2)`  --[south]-->  `红色庄院 (hongse)`

### 段落 2
- **起点**: dongnei (洞内)
  - `洞内 (dongnei)`  --[out]-->  `石洞门 (shimen)`
  - `石洞门 (shimen)`  --[west]-->  `芭蕉洞口 (dongkou)`
  - `芭蕉洞口 (dongkou)`  --[west]-->  `翠云山 (cuiyun1)`
  - `翠云山 (cuiyun1)`  --[northdown]-->  `翠云山 (cuiyun2)`
  - `翠云山 (cuiyun2)`  --[eastdown]-->  `翠云山 (cuiyun3)`
  - `翠云山 (cuiyun3)`  --[northdown]-->  `翠云山 (cuiyun4)`
  - `翠云山 (cuiyun4)`  --[eastdown]-->  `翠云山 (cuiyun5)`
  - `翠云山 (cuiyun5)`  --[north]-->  `山脚 (south3)`
  - `山脚 (south3)`  --[northup]-->  `小山南坡 (south2)`
  - `小山南坡 (south2)`  --[northup]-->  `小山南坡 (south1)`
  - `小山南坡 (south1)`  --[northup]-->  `无名小山 (wuming)`
  - `无名小山 (wuming)`  --[eastdown]-->  `无名小路 (wuming4)`
  - `无名小路 (wuming4)`  --[northdown]-->  `无名小路 (wuming3)`
  - `无名小路 (wuming3)`  --[northdown]-->  `无名小路 (wuming2)`
  - `无名小路 (wuming2)`  --[northeast]-->  `无名小路 (wuming1)`
  - `无名小路 (wuming1)`  --[northeast]-->  `砂砾径 (shalu)`
  - `砂砾径 (shalu)`  --[westup]-->  `山边 (shanbian)`

### 段落 3
- **起点**: hongyan (红岩潭)
- **路径**: 孤立节点或已访问。

### 段落 4
- **起点**: huoyan (火焰山)
- **路径**: 孤立节点或已访问。

### 段落 5
- **起点**: nofire (火焰山)
  - `火焰山 (nofire)`  --[northwest]-->  `山外小路 (shanwai)`

