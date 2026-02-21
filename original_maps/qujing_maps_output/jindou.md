# jindou 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    shanlu8["山路 (shanlu8)"]
    jindou4["金兜山 (jindou4)"]
    dongnei1["洞内 (dongnei1)"]
    shanshi1["山石冈 (shanshi1)"]
    dongnei4["洞内 (dongnei4)"]
    shanlu5["山路 (shanlu5)"]
    jindou1["金兜山 (jindou1)"]
    jindou3["金兜山 (jindou3)"]
    shanshi2["山石冈 (shanshi2)"]
    shanlu1["山路 (shanlu1)"]
    shanlu6["山路 (shanlu6)"]
    shanlu3["山路 (shanlu3)"]
    jindou2["金兜山 (jindou2)"]
    dongnei3["洞内 (dongnei3)"]
    shanlu2["山路 (shanlu2)"]
    dongnei2["洞内 (dongnei2)"]
    shidong["石洞 (shidong)"]
    shanlu4["山路 (shanlu4)"]
    shanlu7["山路 (shanlu7)"]
    dongnei1 --"n"--> shidong
    dongnei1 --"sw"--> dongnei3
    dongnei2 --"e"--> dongnei3
    dongnei2 --"s"--> dongnei4
    dongnei3 --"ne"--> dongnei1
    dongnei3 --"sw"--> dongnei4
    dongnei3 --"w"--> dongnei2
    dongnei4 --"n"--> dongnei2
    dongnei4 --"ne"--> dongnei3
    jindou1 --"s"--> shanshi1
    jindou1 --"sw"--> shanlu2
    jindou2 --"nw"--> shanshi2
    jindou2 --"s"--> jindou4
    jindou3 --"ed"--> shanlu8
    jindou3 --"sw"--> jindou4
    jindou4 --"n"--> jindou2
    jindou4 --"ne"--> jindou3
    shanlu1 --"e"--> shanlu2
    shanlu1 --"sw"--> shanlu3
    shanlu2 --"ne"--> jindou1
    shanlu2 --"w"--> shanlu1
    shanlu3 --"ne"--> shanlu1
    shanlu3 --"sd"--> shanlu7
    shanlu4 --"e"--> shanlu5
    shanlu4 --"sw"--> shanlu8
    shanlu5 --"w"--> shanlu4
    shanlu6 --"eu"--> shanlu7
    shanlu7 --"nu"--> shanlu3
    shanlu7 --"wd"--> shanlu6
    shanlu8 --"ne"--> shanlu4
    shanlu8 --"wu"--> jindou3
    shanshi1 --"n"--> jindou1
    shanshi1 --"se"--> shanshi2
    shanshi2 --"nw"--> shanshi1
    shanshi2 --"se"--> jindou2
    shanshi2 --"sw"--> shidong
    shidong --"ne"--> shanshi2
    shidong --"s"--> dongnei1
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：jindou1 （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: jindou1 (金兜山)
  - `金兜山 (jindou1)`  --[south]-->  `山石冈 (shanshi1)`
  - `山石冈 (shanshi1)`  --[southeast]-->  `山石冈 (shanshi2)`
  - `山石冈 (shanshi2)`  --[southeast]-->  `金兜山 (jindou2)`
  - `金兜山 (jindou2)`  --[south]-->  `金兜山 (jindou4)`
  - `金兜山 (jindou4)`  --[northeast]-->  `金兜山 (jindou3)`
  - `金兜山 (jindou3)`  --[eastdown]-->  `山路 (shanlu8)`
  - `山路 (shanlu8)`  --[northeast]-->  `山路 (shanlu4)`
  - `山路 (shanlu4)`  --[east]-->  `山路 (shanlu5)`
  - `山路 (shanlu5)`  --[west]-->  `山路 (shanlu4)`
  - `山路 (shanlu4)`  --[southwest]-->  `山路 (shanlu8)`
  - `山路 (shanlu8)`  --[westup]-->  `金兜山 (jindou3)`
  - `金兜山 (jindou3)`  --[southwest]-->  `金兜山 (jindou4)`
  - `金兜山 (jindou4)`  --[north]-->  `金兜山 (jindou2)`
  - `金兜山 (jindou2)`  --[northwest]-->  `山石冈 (shanshi2)`
  - `山石冈 (shanshi2)`  --[southwest]-->  `石洞 (shidong)`
  - `石洞 (shidong)`  --[south]-->  `洞内 (dongnei1)`
  - `洞内 (dongnei1)`  --[southwest]-->  `洞内 (dongnei3)`
  - `洞内 (dongnei3)`  --[southwest]-->  `洞内 (dongnei4)`
  - `洞内 (dongnei4)`  --[north]-->  `洞内 (dongnei2)`
  - `洞内 (dongnei2)`  --[east]-->  `洞内 (dongnei3)`
  - `洞内 (dongnei3)`  --[northeast]-->  `洞内 (dongnei1)`
  - `洞内 (dongnei1)`  --[north]-->  `石洞 (shidong)`
  - `石洞 (shidong)`  --[northeast]-->  `山石冈 (shanshi2)`
  - `山石冈 (shanshi2)`  --[northwest]-->  `山石冈 (shanshi1)`
  - `山石冈 (shanshi1)`  --[north]-->  `金兜山 (jindou1)`
  - `金兜山 (jindou1)`  --[southwest]-->  `山路 (shanlu2)`
  - `山路 (shanlu2)`  --[west]-->  `山路 (shanlu1)`
  - `山路 (shanlu1)`  --[southwest]-->  `山路 (shanlu3)`
  - `山路 (shanlu3)`  --[southdown]-->  `山路 (shanlu7)`
  - `山路 (shanlu7)`  --[westdown]-->  `山路 (shanlu6)`

