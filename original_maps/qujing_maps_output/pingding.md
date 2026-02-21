# pingding 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    yalong3["压龙山 (yalong3)"]
    dongmen["洞门 (dongmen)"]
    shan10["山道 (shan10)"]
    shan7["山道 (shan7)"]
    shimen["石门 (shimen)"]
    ping3["平顶山 (ping3)"]
    nandong["南洞 (nandong)"]
    wofang2["卧房 (wofang2)"]
    ping2["平顶山 (ping2)"]
    ping1["平顶山 (ping1)"]
    shan9["山道 (shan9)"]
    beidong["北洞 (beidong)"]
    shan3["山道 (shan3)"]
    wofang1["卧房 (wofang1)"]
    guatan["Unknown (guatan)"]
    dating["大厅 (dating)"]
    yalong1["压龙山 (yalong1)"]
    neidian["内殿 (neidian)"]
    yalong2["压龙山 (yalong2)"]
    shan4["山道 (shan4)"]
    shan6["山道 (shan6)"]
    dongwai["洞外 (dongwai)"]
    ping4["平顶山 (ping4)"]
    shan5["山道 (shan5)"]
    shan11["山道 (shan11)"]
    shilang1["石廊 (shilang1)"]
    shan14["山道 (shan14)"]
    wulin2["乌林子 (wulin2)"]
    wulin1["乌林子 (wulin1)"]
    shan2["山道 (shan2)"]
    qianting["前厅 (qianting)"]
    shan13["山道 (shan13)"]
    shan1["山道 (shan1)"]
    shan8["山道 (shan8)"]
    shilang2["石廊 (shilang2)"]
    shan12["山道 (shan12)"]
    beidong --"sw"--> dongmen
    dating --"w"--> qianting
    dongmen --"e"--> qianting
    dongmen --"ne"--> beidong
    dongmen --"nw"--> dongwai
    dongmen --"s"--> nandong
    dongwai --"nw"--> ping3
    dongwai --"se"--> dongmen
    nandong --"n"--> dongmen
    neidian --"e"--> wofang1
    neidian --"ne"--> shilang2
    neidian --"sw"--> wofang2
    ping1 --"se"--> ping3
    ping1 --"sw"--> ping2
    ping2 --"ne"--> ping1
    ping2 --"s"--> shan3
    ping2 --"se"--> ping4
    ping2 --"sw"--> shan2
    ping3 --"nw"--> ping1
    ping3 --"s"--> ping4
    ping3 --"se"--> dongwai
    ping4 --"n"--> ping3
    ping4 --"nw"--> ping2
    qianting --"e"--> dating
    qianting --"w"--> dongmen
    shan1 --"eu"--> shan2
    shan1 --"sw"--> shan4
    shan10 --"se"--> shan13
    shan10 --"wu"--> shan9
    shan11 --"sw"--> shan13
    shan12 --"ne"--> shan8
    shan12 --"su"--> wulin1
    shan13 --"ne"--> shan11
    shan13 --"nw"--> shan10
    shan14 --"ne"--> wulin2
    shan14 --"sw"--> yalong1
    shan2 --"ne"--> ping2
    shan2 --"wd"--> shan1
    shan3 --"n"--> ping2
    shan3 --"se"--> shan5
    shan4 --"ne"--> shan1
    shan5 --"nw"--> shan3
    shan5 --"sw"--> shan6
    shan6 --"ne"--> shan5
    shan6 --"se"--> shan7
    shan7 --"nw"--> shan6
    shan7 --"s"--> shan8
    shan8 --"ed"--> shan9
    shan8 --"n"--> shan7
    shan8 --"sw"--> shan12
    shan9 --"ed"--> shan10
    shan9 --"wu"--> shan8
    shilang1 --"nw"--> shimen
    shilang1 --"s"--> shilang2
    shilang2 --"n"--> shilang1
    shilang2 --"sw"--> neidian
    shimen --"ne"--> yalong2
    shimen --"se"--> shilang1
    wofang1 --"w"--> neidian
    wofang2 --"ne"--> neidian
    wulin1 --"nd"--> shan12
    wulin1 --"se"--> wulin2
    wulin2 --"nw"--> wulin1
    wulin2 --"sw"--> shan14
    yalong1 --"ne"--> shan14
    yalong1 --"se"--> yalong3
    yalong1 --"su"--> yalong2
    yalong2 --"ed"--> yalong3
    yalong2 --"nd"--> yalong1
    yalong2 --"sw"--> shimen
    yalong3 --"nw"--> yalong1
    yalong3 --"wu"--> yalong2
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：yalong1 （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: yalong1 (压龙山)
  - `压龙山 (yalong1)`  --[northeast]-->  `山道 (shan14)`
  - `山道 (shan14)`  --[northeast]-->  `乌林子 (wulin2)`
  - `乌林子 (wulin2)`  --[northwest]-->  `乌林子 (wulin1)`
  - `乌林子 (wulin1)`  --[northdown]-->  `山道 (shan12)`
  - `山道 (shan12)`  --[northeast]-->  `山道 (shan8)`
  - `山道 (shan8)`  --[eastdown]-->  `山道 (shan9)`
  - `山道 (shan9)`  --[eastdown]-->  `山道 (shan10)`
  - `山道 (shan10)`  --[southeast]-->  `山道 (shan13)`
  - `山道 (shan13)`  --[northeast]-->  `山道 (shan11)`
  - `山道 (shan11)`  --[southwest]-->  `山道 (shan13)`
  - `山道 (shan13)`  --[northwest]-->  `山道 (shan10)`
  - `山道 (shan10)`  --[westup]-->  `山道 (shan9)`
  - `山道 (shan9)`  --[westup]-->  `山道 (shan8)`
  - `山道 (shan8)`  --[north]-->  `山道 (shan7)`
  - `山道 (shan7)`  --[northwest]-->  `山道 (shan6)`
  - `山道 (shan6)`  --[northeast]-->  `山道 (shan5)`
  - `山道 (shan5)`  --[northwest]-->  `山道 (shan3)`
  - `山道 (shan3)`  --[north]-->  `平顶山 (ping2)`
  - `平顶山 (ping2)`  --[northeast]-->  `平顶山 (ping1)`
  - `平顶山 (ping1)`  --[southeast]-->  `平顶山 (ping3)`
  - `平顶山 (ping3)`  --[south]-->  `平顶山 (ping4)`
  - `平顶山 (ping4)`  --[north]-->  `平顶山 (ping3)`
  - `平顶山 (ping3)`  --[southeast]-->  `洞外 (dongwai)`
  - `洞外 (dongwai)`  --[southeast]-->  `洞门 (dongmen)`
  - `洞门 (dongmen)`  --[east]-->  `前厅 (qianting)`
  - `前厅 (qianting)`  --[east]-->  `大厅 (dating)`
  - `大厅 (dating)`  --[west]-->  `前厅 (qianting)`
  - `前厅 (qianting)`  --[west]-->  `洞门 (dongmen)`
  - `洞门 (dongmen)`  --[northeast]-->  `北洞 (beidong)`
  - `北洞 (beidong)`  --[southwest]-->  `洞门 (dongmen)`
  - `洞门 (dongmen)`  --[south]-->  `南洞 (nandong)`
  - `南洞 (nandong)`  --[north]-->  `洞门 (dongmen)`
  - `洞门 (dongmen)`  --[northwest]-->  `洞外 (dongwai)`
  - `洞外 (dongwai)`  --[northwest]-->  `平顶山 (ping3)`
  - `平顶山 (ping3)`  --[northwest]-->  `平顶山 (ping1)`
  - `平顶山 (ping1)`  --[southwest]-->  `平顶山 (ping2)`
  - `平顶山 (ping2)`  --[southwest]-->  `山道 (shan2)`
  - `山道 (shan2)`  --[westdown]-->  `山道 (shan1)`
  - `山道 (shan1)`  --[southwest]-->  `山道 (shan4)`
  - `山道 (shan4)`  --[northeast]-->  `山道 (shan1)`
  - `山道 (shan1)`  --[eastup]-->  `山道 (shan2)`
  - `山道 (shan2)`  --[northeast]-->  `平顶山 (ping2)`
  - `平顶山 (ping2)`  --[south]-->  `山道 (shan3)`
  - `山道 (shan3)`  --[southeast]-->  `山道 (shan5)`
  - `山道 (shan5)`  --[southwest]-->  `山道 (shan6)`
  - `山道 (shan6)`  --[southeast]-->  `山道 (shan7)`
  - `山道 (shan7)`  --[south]-->  `山道 (shan8)`
  - `山道 (shan8)`  --[southwest]-->  `山道 (shan12)`
  - `山道 (shan12)`  --[southup]-->  `乌林子 (wulin1)`
  - `乌林子 (wulin1)`  --[southeast]-->  `乌林子 (wulin2)`
  - `乌林子 (wulin2)`  --[southwest]-->  `山道 (shan14)`
  - `山道 (shan14)`  --[southwest]-->  `压龙山 (yalong1)`
  - `压龙山 (yalong1)`  --[southeast]-->  `压龙山 (yalong3)`
  - `压龙山 (yalong3)`  --[westup]-->  `压龙山 (yalong2)`
  - `压龙山 (yalong2)`  --[southwest]-->  `石门 (shimen)`
  - `石门 (shimen)`  --[southeast]-->  `石廊 (shilang1)`
  - `石廊 (shilang1)`  --[south]-->  `石廊 (shilang2)`
  - `石廊 (shilang2)`  --[southwest]-->  `内殿 (neidian)`
  - `内殿 (neidian)`  --[east]-->  `卧房 (wofang1)`
  - `卧房 (wofang1)`  --[west]-->  `内殿 (neidian)`
  - `内殿 (neidian)`  --[southwest]-->  `卧房 (wofang2)`

### 段落 2
- **起点**: guatan (Unknown)
- **路径**: 孤立节点或已访问。

