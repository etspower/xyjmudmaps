# yinwu 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    rouku["肉库 (rouku)"]
    houyuan["后园 (houyuan)"]
    huangye8["荒野 (huangye8)"]
    huangye1["荒野 (huangye1)"]
    xuanya1["悬崖 (xuanya1)"]
    huangye5["荒野 (huangye5)"]
    caopo5["草坡 (caopo5)"]
    jiankou1["涧口 (jiankou1)"]
    xuanya2["悬崖 (xuanya2)"]
    huangye7["荒野 (huangye7)"]
    shanmen["山门 (shanmen)"]
    huangye4["荒野 (huangye4)"]
    xuanya7["悬崖 (xuanya7)"]
    tianjing["天井 (tianjing)"]
    caopo2["草坡 (caopo2)"]
    zhong["中堂 (zhong)"]
    maowu["茅屋 (maowu)"]
    pian["偏堂 (pian)"]
    xuanya3["悬崖 (xuanya3)"]
    xuanya4["悬崖 (xuanya4)"]
    huangye3["荒野 (huangye3)"]
    caopo1["草坡 (caopo1)"]
    bopiting["剥皮亭 (bopiting)"]
    huangye6["荒野 (huangye6)"]
    lukou["路口 (lukou)"]
    huangye2["荒野 (huangye2)"]
    xuanya8["悬崖 (xuanya8)"]
    xuanya6["悬崖 (xuanya6)"]
    caopo4["草坡 (caopo4)"]
    jiankou2["涧口 (jiankou2)"]
    caopo3["草坡 (caopo3)"]
    xuanya5["悬崖 (xuanya5)"]
    bopiting --"e"--> tianjing
    bopiting --"n"--> houyuan
    bopiting --"se"--> rouku
    bopiting --"w"--> zhong
    caopo1 --"e"--> lukou
    caopo1 --"se"--> caopo3
    caopo2 --"nw"--> lukou
    caopo2 --"se"--> caopo4
    caopo3 --"ne"--> lukou
    caopo3 --"nw"--> caopo1
    caopo3 --"sw"--> caopo5
    caopo4 --"nw"--> caopo2
    caopo4 --"se"--> huangye1
    caopo5 --"ne"--> caopo3
    houyuan --"s"--> bopiting
    huangye1 --"ne"--> jiankou2
    huangye1 --"nw"--> caopo4
    huangye1 --"se"--> huangye6
    huangye1 --"sw"--> huangye5
    huangye2 --"e"--> huangye3
    huangye3 --"e"--> huangye4
    huangye3 --"w"--> huangye2
    huangye4 --"e"--> huangye5
    huangye4 --"w"--> huangye3
    huangye5 --"ne"--> huangye1
    huangye5 --"w"--> huangye4
    huangye6 --"e"--> huangye7
    huangye6 --"nw"--> huangye1
    huangye6 --"sw"--> huangye8
    huangye7 --"w"--> huangye6
    huangye8 --"ne"--> huangye6
    huangye8 --"se"--> maowu
    jiankou1 --"nu"--> xuanya7
    jiankou2 --"sw"--> huangye1
    lukou --"ne"--> xuanya3
    lukou --"nw"--> xuanya5
    lukou --"se"--> caopo2
    lukou --"sw"--> caopo3
    lukou --"w"--> caopo1
    maowu --"nw"--> huangye8
    pian --"e"--> zhong
    pian --"nw"--> shanmen
    rouku --"nw"--> bopiting
    tianjing --"w"--> bopiting
    xuanya1 --"e"--> xuanya2
    xuanya1 --"sw"--> xuanya6
    xuanya2 --"sd"--> xuanya5
    xuanya2 --"w"--> xuanya1
    xuanya3 --"e"--> xuanya4
    xuanya3 --"sw"--> lukou
    xuanya4 --"se"--> xuanya7
    xuanya4 --"w"--> xuanya3
    xuanya5 --"nu"--> xuanya2
    xuanya5 --"se"--> lukou
    xuanya6 --"ne"--> xuanya1
    xuanya6 --"sd"--> xuanya8
    xuanya7 --"nw"--> xuanya4
    xuanya7 --"sd"--> jiankou1
    xuanya8 --"nu"--> xuanya6
    zhong --"e"--> bopiting
    zhong --"w"--> pian
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：huangye1 （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: huangye1 (荒野)
  - `荒野 (huangye1)`  --[northeast]-->  `涧口 (jiankou2)`
  - `涧口 (jiankou2)`  --[southwest]-->  `荒野 (huangye1)`
  - `荒野 (huangye1)`  --[northwest]-->  `草坡 (caopo4)`
  - `草坡 (caopo4)`  --[northwest]-->  `草坡 (caopo2)`
  - `草坡 (caopo2)`  --[northwest]-->  `路口 (lukou)`
  - `路口 (lukou)`  --[northeast]-->  `悬崖 (xuanya3)`
  - `悬崖 (xuanya3)`  --[east]-->  `悬崖 (xuanya4)`
  - `悬崖 (xuanya4)`  --[southeast]-->  `悬崖 (xuanya7)`
  - `悬崖 (xuanya7)`  --[southdown]-->  `涧口 (jiankou1)`
  - `涧口 (jiankou1)`  --[northup]-->  `悬崖 (xuanya7)`
  - `悬崖 (xuanya7)`  --[northwest]-->  `悬崖 (xuanya4)`
  - `悬崖 (xuanya4)`  --[west]-->  `悬崖 (xuanya3)`
  - `悬崖 (xuanya3)`  --[southwest]-->  `路口 (lukou)`
  - `路口 (lukou)`  --[northwest]-->  `悬崖 (xuanya5)`
  - `悬崖 (xuanya5)`  --[northup]-->  `悬崖 (xuanya2)`
  - `悬崖 (xuanya2)`  --[west]-->  `悬崖 (xuanya1)`
  - `悬崖 (xuanya1)`  --[southwest]-->  `悬崖 (xuanya6)`
  - `悬崖 (xuanya6)`  --[southdown]-->  `悬崖 (xuanya8)`
  - `悬崖 (xuanya8)`  --[northup]-->  `悬崖 (xuanya6)`
  - `悬崖 (xuanya6)`  --[northeast]-->  `悬崖 (xuanya1)`
  - `悬崖 (xuanya1)`  --[east]-->  `悬崖 (xuanya2)`
  - `悬崖 (xuanya2)`  --[southdown]-->  `悬崖 (xuanya5)`
  - `悬崖 (xuanya5)`  --[southeast]-->  `路口 (lukou)`
  - `路口 (lukou)`  --[southwest]-->  `草坡 (caopo3)`
  - `草坡 (caopo3)`  --[northwest]-->  `草坡 (caopo1)`
  - `草坡 (caopo1)`  --[southeast]-->  `草坡 (caopo3)`
  - `草坡 (caopo3)`  --[southwest]-->  `草坡 (caopo5)`
  - `草坡 (caopo5)`  --[northeast]-->  `草坡 (caopo3)`
  - `草坡 (caopo3)`  --[northeast]-->  `路口 (lukou)`
  - `路口 (lukou)`  --[southeast]-->  `草坡 (caopo2)`
  - `草坡 (caopo2)`  --[southeast]-->  `草坡 (caopo4)`
  - `草坡 (caopo4)`  --[southeast]-->  `荒野 (huangye1)`
  - `荒野 (huangye1)`  --[southeast]-->  `荒野 (huangye6)`
  - `荒野 (huangye6)`  --[east]-->  `荒野 (huangye7)`
  - `荒野 (huangye7)`  --[west]-->  `荒野 (huangye6)`
  - `荒野 (huangye6)`  --[southwest]-->  `荒野 (huangye8)`
  - `荒野 (huangye8)`  --[southeast]-->  `茅屋 (maowu)`
  - `茅屋 (maowu)`  --[northwest]-->  `荒野 (huangye8)`
  - `荒野 (huangye8)`  --[northeast]-->  `荒野 (huangye6)`
  - `荒野 (huangye6)`  --[northwest]-->  `荒野 (huangye1)`
  - `荒野 (huangye1)`  --[southwest]-->  `荒野 (huangye5)`
  - `荒野 (huangye5)`  --[west]-->  `荒野 (huangye4)`
  - `荒野 (huangye4)`  --[west]-->  `荒野 (huangye3)`
  - `荒野 (huangye3)`  --[west]-->  `荒野 (huangye2)`

### 段落 2
- **起点**: bopiting (剥皮亭)
  - `剥皮亭 (bopiting)`  --[east]-->  `天井 (tianjing)`
  - `天井 (tianjing)`  --[west]-->  `剥皮亭 (bopiting)`
  - `剥皮亭 (bopiting)`  --[north]-->  `后园 (houyuan)`
  - `后园 (houyuan)`  --[south]-->  `剥皮亭 (bopiting)`
  - `剥皮亭 (bopiting)`  --[southeast]-->  `肉库 (rouku)`
  - `肉库 (rouku)`  --[northwest]-->  `剥皮亭 (bopiting)`
  - `剥皮亭 (bopiting)`  --[west]-->  `中堂 (zhong)`
  - `中堂 (zhong)`  --[west]-->  `偏堂 (pian)`
  - `偏堂 (pian)`  --[northwest]-->  `山门 (shanmen)`

