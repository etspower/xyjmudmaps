# wudidong 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    tang-gate["殿门 (tang-gate)"]
    square2["甬道 (square2)"]
    dong2["前洞 (dong2)"]
    biyaoshi["避妖室 (biyaoshi)"]
    houyuan["后院 (houyuan)"]
    steamer["蒸笼 (steamer)"]
    yadi["崖底 (yadi)"]
    dong["山顶 (dong)"]
    zhanghome["老张家 (zhanghome)"]
    mishi["暗室 (mishi)"]
    road1["村中小路 (road1)"]
    jail["狱门 (jail)"]
    cave2["绝崖 (cave2)"]
    dragon-room["龙穴 (dragon-room)"]
    inner-bedroom["寝室 (inner-bedroom)"]
    firemount-wudidong1["取经路 (firemount-wudidong1)"]
    bedroom["寝室 (bedroom)"]
    book-cave1["洞穴 (book-cave1)"]
    wdd_bedroom["卧房 (wdd_bedroom)"]
    book-cave2["洞穴 (book-cave2)"]
    firemount-wudidong3["取经路 (firemount-wudidong3)"]
    road3["村中小路 (road3)"]
    bedroom-gate["彩楼 (bedroom-gate)"]
    temple-gate["华严寺 (temple-gate)"]
    shanlu1["山腹 (shanlu1)"]
    cave1["秘洞 (cave1)"]
    guanjia["偏洞 (guanjia)"]
    exit["小村口 (exit)"]
    lock["石洞 (lock)"]
    smithy["铁匠铺 (smithy)"]
    shop["张家老店 (shop)"]
    shanlu3["山谷 (shanlu3)"]
    gongshi["供室 (gongshi)"]
    dibaohouse["地保家 (dibaohouse)"]
    temple-qiandian["小庙前殿 (temple-qiandian)"]
    temple-houdian["后殿 (temple-houdian)"]
    shanlu2["山腹 (shanlu2)"]
    road2["村中小路 (road2)"]
    daxiong-baodian["大雄宝殿 (daxiong-baodian)"]
    well["井底 (well)"]
    dong1["洞门 (dong1)"]
    houdong["后洞 (houdong)"]
    trap["石洞深处 (trap)"]
    xuetang["学堂 (xuetang)"]
    monk["狱中 (monk)"]
    entrance["小村口 (entrance)"]
    kitchen["厨房 (kitchen)"]
    firemount-wudidong2["小山头 (firemount-wudidong2)"]
    shanlu4["黑松林 (shanlu4)"]
    inner-tang["大殿 (inner-tang)"]
    punish["黑暗中 (punish)"]
    kefang["客房 (kefang)"]
    weaponry["兵器库 (weaponry)"]
    bedroom --"w"--> temple-qiandian
    bedroom-gate --"e"--> inner-bedroom
    book-cave1 --"up"--> weaponry
    cave1 --"【leap】"--> yadi
    dibaohouse --"s"--> road1
    dong1 --"up"--> dong
    dong2 --"n"--> square2
    dong2 --"s"--> dong1
    dong2 --"w"--> kitchen
    entrance --"w"--> road1
    firemount-wudidong2 --"ed"--> firemount-wudidong1
    firemount-wudidong3 --"sw"--> entrance
    gongshi --"e"--> cave2
    houdong --"e"--> bedroom-gate
    houdong --"n"--> tang-gate
    jail --"s"--> trap
    kefang --"n"--> shop
    lock --"n"--> trap
    road1 --"e"--> entrance
    road1 --"n"--> dibaohouse
    road1 --"w"--> road2
    road2 --"n"--> smithy
    road2 --"s"--> shop
    road2 --"w"--> road3
    road3 --"e"--> road2
    road3 --"n"--> xuetang
    road3 --"s"--> zhanghome
    shanlu1 --"sw"--> shanlu2
    shanlu2 --"su"--> shanlu3
    shanlu3 --"su"--> shanlu4
    shanlu4 --"nd"--> shanlu3
    shop --"n"--> road2
    shop --"s"--> kefang
    square2 --"e"--> weaponry
    square2 --"s"--> dong2
    square2 --"w"--> guanjia
    tang-gate --"n"--> inner-tang
    temple-qiandian --"n"--> road1
    trap --"s"--> lock
    well --"e"--> dragon-room
    xuetang --"s"--> road3
    zhanghome --"n"--> road3
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：firemount-wudidong3 （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: firemount-wudidong3 (取经路)
  - `取经路 (firemount-wudidong3)`  --[southwest]-->  `小村口 (entrance)`
  - `小村口 (entrance)`  --[west]-->  `村中小路 (road1)`
  - `村中小路 (road1)`  --[north]-->  `地保家 (dibaohouse)`
  - `地保家 (dibaohouse)`  --[south]-->  `村中小路 (road1)`
  - `村中小路 (road1)`  --[west]-->  `村中小路 (road2)`
  - `村中小路 (road2)`  --[north]-->  `铁匠铺 (smithy)`

### 段落 2
- **起点**: bedroom (寝室)
  - `寝室 (bedroom)`  --[west]-->  `小庙前殿 (temple-qiandian)`
  - `小庙前殿 (temple-qiandian)`  --[north]-->  `村中小路 (road1)`
  - `村中小路 (road1)`  --[west]-->  `村中小路 (road2)`
  - `村中小路 (road2)`  --[south]-->  `张家老店 (shop)`
  - `张家老店 (shop)`  --[south]-->  `客房 (kefang)`
  - `客房 (kefang)`  --[north]-->  `张家老店 (shop)`
  - `张家老店 (shop)`  --[north]-->  `村中小路 (road2)`
  - `村中小路 (road2)`  --[west]-->  `村中小路 (road3)`
  - `村中小路 (road3)`  --[north]-->  `学堂 (xuetang)`
  - `学堂 (xuetang)`  --[south]-->  `村中小路 (road3)`
  - `村中小路 (road3)`  --[south]-->  `老张家 (zhanghome)`

### 段落 3
- **起点**: bedroom-gate (彩楼)
  - `彩楼 (bedroom-gate)`  --[east]-->  `寝室 (inner-bedroom)`

### 段落 4
- **起点**: biyaoshi (避妖室)
- **路径**: 孤立节点或已访问。

### 段落 5
- **起点**: book-cave1 (洞穴)
  - `洞穴 (book-cave1)`  --[up]-->  `兵器库 (weaponry)`

### 段落 6
- **起点**: book-cave2 (洞穴)
- **路径**: 孤立节点或已访问。

### 段落 7
- **起点**: cave1 (秘洞)
  - `秘洞 (cave1)`  --[【leap】]-->  `崖底 (yadi)`

### 段落 8
- **起点**: cave2 (绝崖)
- **路径**: 孤立节点或已访问。

### 段落 9
- **起点**: daxiong-baodian (大雄宝殿)
- **路径**: 孤立节点或已访问。

### 段落 10
- **起点**: dong (山顶)
- **路径**: 孤立节点或已访问。

### 段落 11
- **起点**: dong1 (洞门)
- **路径**: 孤立节点或已访问。

### 段落 12
- **起点**: dong2 (前洞)
  - `前洞 (dong2)`  --[north]-->  `甬道 (square2)`
  - `甬道 (square2)`  --[west]-->  `偏洞 (guanjia)`

### 段落 13
- **起点**: dragon-room (龙穴)
- **路径**: 孤立节点或已访问。

### 段落 14
- **起点**: exit (小村口)
- **路径**: 孤立节点或已访问。

### 段落 15
- **起点**: firemount-wudidong1 (取经路)
- **路径**: 孤立节点或已访问。

### 段落 16
- **起点**: firemount-wudidong2 (小山头)
- **路径**: 孤立节点或已访问。

### 段落 17
- **起点**: gongshi (供室)
- **路径**: 孤立节点或已访问。

### 段落 18
- **起点**: houdong (后洞)
  - `后洞 (houdong)`  --[north]-->  `殿门 (tang-gate)`
  - `殿门 (tang-gate)`  --[north]-->  `大殿 (inner-tang)`

### 段落 19
- **起点**: houyuan (后院)
- **路径**: 孤立节点或已访问。

### 段落 20
- **起点**: jail (狱门)
  - `狱门 (jail)`  --[south]-->  `石洞深处 (trap)`
  - `石洞深处 (trap)`  --[south]-->  `石洞 (lock)`

### 段落 21
- **起点**: kitchen (厨房)
- **路径**: 孤立节点或已访问。

### 段落 22
- **起点**: mishi (暗室)
- **路径**: 孤立节点或已访问。

### 段落 23
- **起点**: monk (狱中)
- **路径**: 孤立节点或已访问。

### 段落 24
- **起点**: punish (黑暗中)
- **路径**: 孤立节点或已访问。

### 段落 25
- **起点**: shanlu1 (山腹)
  - `山腹 (shanlu1)`  --[southwest]-->  `山腹 (shanlu2)`
  - `山腹 (shanlu2)`  --[southup]-->  `山谷 (shanlu3)`
  - `山谷 (shanlu3)`  --[southup]-->  `黑松林 (shanlu4)`

### 段落 26
- **起点**: steamer (蒸笼)
- **路径**: 孤立节点或已访问。

### 段落 27
- **起点**: temple-gate (华严寺)
- **路径**: 孤立节点或已访问。

### 段落 28
- **起点**: temple-houdian (后殿)
- **路径**: 孤立节点或已访问。

### 段落 29
- **起点**: wdd_bedroom (卧房)
- **路径**: 孤立节点或已访问。

### 段落 30
- **起点**: well (井底)
- **路径**: 孤立节点或已访问。

