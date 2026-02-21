# jilei 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    shan10["山道 (shan10)"]
    shan7["山道 (shan7)"]
    jilei2["积雷山 (jilei2)"]
    jilei1["积雷山 (jilei1)"]
    shan9["山道 (shan9)"]
    shan3["山道 (shan3)"]
    dating["大厅 (dating)"]
    jilei3["积雷山 (jilei3)"]
    woshi["卧室 (woshi)"]
    shan4["山道 (shan4)"]
    shilang["石廊 (shilang)"]
    shan6["山道 (shan6)"]
    canting["餐厅 (canting)"]
    shan5["山道 (shan5)"]
    shan11["山道 (shan11)"]
    cangku["仓库 (cangku)"]
    shidong["石洞门 (shidong)"]
    shan2["山道 (shan2)"]
    shan1["山道 (shan1)"]
    shan8["山道 (shan8)"]
    cangku --"ne"--> canting
    canting --"e"--> dating
    canting --"sw"--> cangku
    dating --"ne"--> shilang
    dating --"se"--> woshi
    dating --"w"--> canting
    jilei1 --"ne"--> shan11
    jilei1 --"se"--> jilei3
    jilei1 --"sw"--> jilei2
    jilei2 --"ne"--> jilei1
    jilei2 --"s"--> shidong
    jilei3 --"nw"--> jilei1
    jilei3 --"sw"--> shidong
    shan1 --"se"--> shan2
    shan10 --"su"--> shan11
    shan10 --"w"--> shan9
    shan11 --"nd"--> shan10
    shan11 --"sw"--> jilei1
    shan2 --"e"--> shan3
    shan2 --"nw"--> shan1
    shan3 --"se"--> shan6
    shan3 --"sw"--> shan5
    shan3 --"w"--> shan2
    shan4 --"sw"--> shan6
    shan5 --"ne"--> shan3
    shan5 --"su"--> shan7
    shan6 --"ne"--> shan4
    shan6 --"nw"--> shan3
    shan7 --"nd"--> shan5
    shan7 --"sw"--> shan8
    shan8 --"ne"--> shan7
    shan8 --"se"--> shan9
    shan9 --"e"--> shan10
    shan9 --"nw"--> shan8
    shidong --"n"--> jilei2
    shidong --"ne"--> jilei3
    shidong --"se"--> shilang
    shilang --"nw"--> shidong
    shilang --"sw"--> dating
    woshi --"nw"--> dating
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：jilei1 （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: jilei1 (积雷山)
  - `积雷山 (jilei1)`  --[northeast]-->  `山道 (shan11)`
  - `山道 (shan11)`  --[northdown]-->  `山道 (shan10)`
  - `山道 (shan10)`  --[west]-->  `山道 (shan9)`
  - `山道 (shan9)`  --[northwest]-->  `山道 (shan8)`
  - `山道 (shan8)`  --[northeast]-->  `山道 (shan7)`
  - `山道 (shan7)`  --[northdown]-->  `山道 (shan5)`
  - `山道 (shan5)`  --[northeast]-->  `山道 (shan3)`
  - `山道 (shan3)`  --[southeast]-->  `山道 (shan6)`
  - `山道 (shan6)`  --[northeast]-->  `山道 (shan4)`
  - `山道 (shan4)`  --[southwest]-->  `山道 (shan6)`
  - `山道 (shan6)`  --[northwest]-->  `山道 (shan3)`
  - `山道 (shan3)`  --[west]-->  `山道 (shan2)`
  - `山道 (shan2)`  --[northwest]-->  `山道 (shan1)`
  - `山道 (shan1)`  --[southeast]-->  `山道 (shan2)`
  - `山道 (shan2)`  --[east]-->  `山道 (shan3)`
  - `山道 (shan3)`  --[southwest]-->  `山道 (shan5)`
  - `山道 (shan5)`  --[southup]-->  `山道 (shan7)`
  - `山道 (shan7)`  --[southwest]-->  `山道 (shan8)`
  - `山道 (shan8)`  --[southeast]-->  `山道 (shan9)`
  - `山道 (shan9)`  --[east]-->  `山道 (shan10)`
  - `山道 (shan10)`  --[southup]-->  `山道 (shan11)`
  - `山道 (shan11)`  --[southwest]-->  `积雷山 (jilei1)`
  - `积雷山 (jilei1)`  --[southeast]-->  `积雷山 (jilei3)`
  - `积雷山 (jilei3)`  --[southwest]-->  `石洞门 (shidong)`
  - `石洞门 (shidong)`  --[north]-->  `积雷山 (jilei2)`
  - `积雷山 (jilei2)`  --[south]-->  `石洞门 (shidong)`
  - `石洞门 (shidong)`  --[southeast]-->  `石廊 (shilang)`
  - `石廊 (shilang)`  --[southwest]-->  `大厅 (dating)`
  - `大厅 (dating)`  --[southeast]-->  `卧室 (woshi)`
  - `卧室 (woshi)`  --[northwest]-->  `大厅 (dating)`
  - `大厅 (dating)`  --[west]-->  `餐厅 (canting)`
  - `餐厅 (canting)`  --[southwest]-->  `仓库 (cangku)`

