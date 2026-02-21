# lingshan 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    yimen["一门 (yimen)"]
    baoge2["宝阁 (baoge2)"]
    sidian37["寺殿 (sidian37)"]
    sidian32["寺殿 (sidian32)"]
    sidian66["寺殿 (sidian66)"]
    daxiong["大雄宝殿 (daxiong)"]
    sidian47["寺殿 (sidian47)"]
    sidian11["寺殿 (sidian11)"]
    yang3["阳明道 (yang3)"]
    dalu3["大路 (dalu3)"]
    houdian["后殿 (houdian)"]
    sidian26["寺殿 (sidian26)"]
    sidian74["寺殿 (sidian74)"]
    sidian62["寺殿 (sidian62)"]
    shanjiao["灵山脚 (shanjiao)"]
    sidian35["寺殿 (sidian35)"]
    siqian["寺前 (siqian)"]
    sidian36["寺殿 (sidian36)"]
    sidian71["寺殿 (sidian71)"]
    sidian41["寺殿 (sidian41)"]
    sidian15["寺殿 (sidian15)"]
    sidian72["寺殿 (sidian72)"]
    sidian12["寺殿 (sidian12)"]
    dumuqiao["独木桥 (dumuqiao)"]
    sidian65["寺殿 (sidian65)"]
    sidian21["寺殿 (sidian21)"]
    dalu1["大路 (dalu1)"]
    yang2["阳明道 (yang2)"]
    sidian23["寺殿 (sidian23)"]
    sanmen["三门 (sanmen)"]
    sidian51["寺殿 (sidian51)"]
    sidian63["寺殿 (sidian63)"]
    sidian77["寺殿 (sidian77)"]
    sidian64["寺殿 (sidian64)"]
    sidian76["寺殿 (sidian76)"]
    sidian16["寺殿 (sidian16)"]
    lingyun2["凌云渡 (lingyun2)"]
    yang4["阳明道 (yang4)"]
    lingyun1["凌云渡 (lingyun1)"]
    sidian75["寺殿 (sidian75)"]
    sidian13["寺殿 (sidian13)"]
    sidian33["寺殿 (sidian33)"]
    sidian73["寺殿 (sidian73)"]
    baoge1["宝阁 (baoge1)"]
    sidian22["寺殿 (sidian22)"]
    sidian17["寺殿 (sidian17)"]
    dalu2["大路 (dalu2)"]
    sidian57["寺殿 (sidian57)"]
    zhenlou1["珍楼 (zhenlou1)"]
    ermen["二门 (ermen)"]
    sidian25["寺殿 (sidian25)"]
    sidian31["寺殿 (sidian31)"]
    shandian["灵山巅 (shandian)"]
    sidian27["寺殿 (sidian27)"]
    yang1["阳明道 (yang1)"]
    zhenlou2["珍楼 (zhenlou2)"]
    sidian67["寺殿 (sidian67)"]
    sidian61["寺殿 (sidian61)"]
    baoge1 --"up"--> baoge2
    baoge1 --"w"--> daxiong
    baoge2 --"down"--> baoge1
    dalu1 --"e"--> dalu2
    dalu1 --"s"--> shanjiao
    dalu2 --"e"--> dalu3
    dalu2 --"w"--> dalu1
    dalu3 --"e"--> dalu1
    dalu3 --"w"--> dalu2
    daxiong --"e"--> baoge1
    daxiong --"n"--> sanmen
    daxiong --"s"--> houdian
    daxiong --"w"--> zhenlou1
    dumuqiao --"nw"--> lingyun1
    dumuqiao --"s"--> lingyun2
    ermen --"e"--> sidian25
    ermen --"n"--> yimen
    ermen --"s"--> sanmen
    ermen --"w"--> sidian23
    houdian --"n"--> daxiong
    lingyun1 --"se"--> dumuqiao
    lingyun1 --"wu"--> shandian
    lingyun2 --"n"--> dumuqiao
    lingyun2 --"se"--> yang1
    sanmen --"e"--> sidian35
    sanmen --"n"--> ermen
    sanmen --"s"--> daxiong
    sanmen --"w"--> sidian33
    shandian --"ed"--> lingyun1
    shandian --"s"--> siqian
    shanjiao --"n"--> dalu1
    shanjiao --"wu"--> yang3
    sidian11 --"e"--> sidian12
    sidian11 --"s"--> sidian21
    sidian12 --"e"--> sidian13
    sidian12 --"w"--> sidian11
    sidian13 --"e"--> yimen
    sidian13 --"w"--> sidian12
    sidian15 --"e"--> sidian16
    sidian15 --"w"--> yimen
    sidian16 --"e"--> sidian17
    sidian16 --"w"--> sidian15
    sidian17 --"s"--> sidian27
    sidian17 --"w"--> sidian16
    sidian21 --"e"--> sidian22
    sidian21 --"n"--> sidian11
    sidian21 --"s"--> sidian31
    sidian22 --"e"--> sidian23
    sidian22 --"w"--> sidian21
    sidian23 --"e"--> ermen
    sidian23 --"w"--> sidian22
    sidian25 --"e"--> sidian26
    sidian25 --"w"--> ermen
    sidian26 --"e"--> sidian27
    sidian26 --"w"--> sidian25
    sidian27 --"n"--> sidian17
    sidian27 --"s"--> sidian37
    sidian27 --"w"--> sidian26
    sidian31 --"e"--> sidian32
    sidian31 --"n"--> sidian21
    sidian31 --"s"--> sidian41
    sidian32 --"e"--> sidian33
    sidian32 --"w"--> sidian31
    sidian33 --"e"--> sanmen
    sidian33 --"w"--> sidian32
    sidian35 --"e"--> sidian36
    sidian35 --"w"--> sanmen
    sidian36 --"e"--> sidian37
    sidian36 --"w"--> sidian35
    sidian37 --"n"--> sidian27
    sidian37 --"s"--> sidian47
    sidian37 --"w"--> sidian36
    sidian41 --"n"--> sidian31
    sidian41 --"s"--> sidian51
    sidian47 --"n"--> sidian37
    sidian47 --"s"--> sidian57
    sidian51 --"n"--> sidian41
    sidian51 --"s"--> sidian61
    sidian57 --"n"--> sidian47
    sidian57 --"s"--> sidian67
    sidian61 --"e"--> sidian62
    sidian61 --"n"--> sidian51
    sidian61 --"s"--> sidian71
    sidian62 --"e"--> sidian63
    sidian62 --"w"--> sidian61
    sidian63 --"e"--> sidian64
    sidian63 --"w"--> sidian62
    sidian64 --"e"--> sidian65
    sidian64 --"w"--> sidian63
    sidian65 --"e"--> sidian66
    sidian65 --"w"--> sidian64
    sidian66 --"e"--> sidian67
    sidian66 --"w"--> sidian65
    sidian67 --"n"--> sidian57
    sidian67 --"s"--> sidian77
    sidian67 --"w"--> sidian66
    sidian71 --"e"--> sidian72
    sidian71 --"n"--> sidian61
    sidian72 --"e"--> sidian73
    sidian72 --"w"--> sidian71
    sidian73 --"e"--> sidian74
    sidian73 --"w"--> sidian72
    sidian74 --"e"--> sidian75
    sidian74 --"w"--> sidian73
    sidian75 --"e"--> sidian76
    sidian75 --"w"--> sidian74
    sidian76 --"e"--> sidian77
    sidian76 --"w"--> sidian75
    sidian77 --"n"--> sidian67
    sidian77 --"w"--> sidian76
    siqian --"n"--> shandian
    siqian --"s"--> yimen
    yang1 --"ed"--> yang2
    yang1 --"nw"--> lingyun2
    yang2 --"sd"--> yang4
    yang2 --"wu"--> yang1
    yang3 --"ed"--> shanjiao
    yang3 --"sw"--> yang4
    yang4 --"ne"--> yang3
    yang4 --"nu"--> yang2
    yimen --"e"--> sidian15
    yimen --"n"--> siqian
    yimen --"s"--> ermen
    yimen --"w"--> sidian13
    zhenlou1 --"e"--> daxiong
    zhenlou1 --"up"--> zhenlou2
    zhenlou2 --"down"--> zhenlou1
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：baoge1 （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: baoge1 (宝阁)
  - `宝阁 (baoge1)`  --[up]-->  `宝阁 (baoge2)`
  - `宝阁 (baoge2)`  --[down]-->  `宝阁 (baoge1)`
  - `宝阁 (baoge1)`  --[west]-->  `大雄宝殿 (daxiong)`
  - `大雄宝殿 (daxiong)`  --[north]-->  `三门 (sanmen)`
  - `三门 (sanmen)`  --[east]-->  `寺殿 (sidian35)`
  - `寺殿 (sidian35)`  --[east]-->  `寺殿 (sidian36)`
  - `寺殿 (sidian36)`  --[east]-->  `寺殿 (sidian37)`
  - `寺殿 (sidian37)`  --[north]-->  `寺殿 (sidian27)`
  - `寺殿 (sidian27)`  --[north]-->  `寺殿 (sidian17)`
  - `寺殿 (sidian17)`  --[west]-->  `寺殿 (sidian16)`
  - `寺殿 (sidian16)`  --[west]-->  `寺殿 (sidian15)`
  - `寺殿 (sidian15)`  --[west]-->  `一门 (yimen)`
  - `一门 (yimen)`  --[north]-->  `寺前 (siqian)`
  - `寺前 (siqian)`  --[north]-->  `灵山巅 (shandian)`
  - `灵山巅 (shandian)`  --[eastdown]-->  `凌云渡 (lingyun1)`
  - `凌云渡 (lingyun1)`  --[southeast]-->  `独木桥 (dumuqiao)`
  - `独木桥 (dumuqiao)`  --[south]-->  `凌云渡 (lingyun2)`
  - `凌云渡 (lingyun2)`  --[southeast]-->  `阳明道 (yang1)`
  - `阳明道 (yang1)`  --[eastdown]-->  `阳明道 (yang2)`
  - `阳明道 (yang2)`  --[southdown]-->  `阳明道 (yang4)`
  - `阳明道 (yang4)`  --[northeast]-->  `阳明道 (yang3)`
  - `阳明道 (yang3)`  --[eastdown]-->  `灵山脚 (shanjiao)`
  - `灵山脚 (shanjiao)`  --[north]-->  `大路 (dalu1)`
  - `大路 (dalu1)`  --[east]-->  `大路 (dalu2)`
  - `大路 (dalu2)`  --[east]-->  `大路 (dalu3)`
  - `大路 (dalu3)`  --[east]-->  `大路 (dalu1)`
  - `大路 (dalu1)`  --[south]-->  `灵山脚 (shanjiao)`
  - `灵山脚 (shanjiao)`  --[westup]-->  `阳明道 (yang3)`
  - `阳明道 (yang3)`  --[southwest]-->  `阳明道 (yang4)`
  - `阳明道 (yang4)`  --[northup]-->  `阳明道 (yang2)`
  - `阳明道 (yang2)`  --[westup]-->  `阳明道 (yang1)`
  - `阳明道 (yang1)`  --[northwest]-->  `凌云渡 (lingyun2)`
  - `凌云渡 (lingyun2)`  --[north]-->  `独木桥 (dumuqiao)`
  - `独木桥 (dumuqiao)`  --[northwest]-->  `凌云渡 (lingyun1)`
  - `凌云渡 (lingyun1)`  --[westup]-->  `灵山巅 (shandian)`
  - `灵山巅 (shandian)`  --[south]-->  `寺前 (siqian)`
  - `寺前 (siqian)`  --[south]-->  `一门 (yimen)`
  - `一门 (yimen)`  --[south]-->  `二门 (ermen)`
  - `二门 (ermen)`  --[east]-->  `寺殿 (sidian25)`
  - `寺殿 (sidian25)`  --[east]-->  `寺殿 (sidian26)`
  - `寺殿 (sidian26)`  --[east]-->  `寺殿 (sidian27)`
  - `寺殿 (sidian27)`  --[south]-->  `寺殿 (sidian37)`
  - `寺殿 (sidian37)`  --[south]-->  `寺殿 (sidian47)`
  - `寺殿 (sidian47)`  --[south]-->  `寺殿 (sidian57)`
  - `寺殿 (sidian57)`  --[south]-->  `寺殿 (sidian67)`
  - `寺殿 (sidian67)`  --[south]-->  `寺殿 (sidian77)`
  - `寺殿 (sidian77)`  --[west]-->  `寺殿 (sidian76)`
  - `寺殿 (sidian76)`  --[west]-->  `寺殿 (sidian75)`
  - `寺殿 (sidian75)`  --[west]-->  `寺殿 (sidian74)`
  - `寺殿 (sidian74)`  --[west]-->  `寺殿 (sidian73)`
  - `寺殿 (sidian73)`  --[west]-->  `寺殿 (sidian72)`
  - `寺殿 (sidian72)`  --[west]-->  `寺殿 (sidian71)`
  - `寺殿 (sidian71)`  --[north]-->  `寺殿 (sidian61)`
  - `寺殿 (sidian61)`  --[east]-->  `寺殿 (sidian62)`
  - `寺殿 (sidian62)`  --[east]-->  `寺殿 (sidian63)`
  - `寺殿 (sidian63)`  --[east]-->  `寺殿 (sidian64)`
  - `寺殿 (sidian64)`  --[east]-->  `寺殿 (sidian65)`
  - `寺殿 (sidian65)`  --[east]-->  `寺殿 (sidian66)`
  - `寺殿 (sidian66)`  --[west]-->  `寺殿 (sidian65)`
  - `寺殿 (sidian65)`  --[west]-->  `寺殿 (sidian64)`
  - `寺殿 (sidian64)`  --[west]-->  `寺殿 (sidian63)`
  - `寺殿 (sidian63)`  --[west]-->  `寺殿 (sidian62)`
  - `寺殿 (sidian62)`  --[west]-->  `寺殿 (sidian61)`
  - `寺殿 (sidian61)`  --[north]-->  `寺殿 (sidian51)`
  - `寺殿 (sidian51)`  --[north]-->  `寺殿 (sidian41)`
  - `寺殿 (sidian41)`  --[north]-->  `寺殿 (sidian31)`
  - `寺殿 (sidian31)`  --[east]-->  `寺殿 (sidian32)`
  - `寺殿 (sidian32)`  --[east]-->  `寺殿 (sidian33)`
  - `寺殿 (sidian33)`  --[east]-->  `三门 (sanmen)`
  - `三门 (sanmen)`  --[north]-->  `二门 (ermen)`
  - `二门 (ermen)`  --[west]-->  `寺殿 (sidian23)`
  - `寺殿 (sidian23)`  --[west]-->  `寺殿 (sidian22)`
  - `寺殿 (sidian22)`  --[west]-->  `寺殿 (sidian21)`
  - `寺殿 (sidian21)`  --[north]-->  `寺殿 (sidian11)`
  - `寺殿 (sidian11)`  --[east]-->  `寺殿 (sidian12)`
  - `寺殿 (sidian12)`  --[east]-->  `寺殿 (sidian13)`
  - `寺殿 (sidian13)`  --[east]-->  `一门 (yimen)`
  - `一门 (yimen)`  --[south]-->  `二门 (ermen)`
  - `二门 (ermen)`  --[south]-->  `三门 (sanmen)`
  - `三门 (sanmen)`  --[south]-->  `大雄宝殿 (daxiong)`
  - `大雄宝殿 (daxiong)`  --[south]-->  `后殿 (houdian)`
  - `后殿 (houdian)`  --[north]-->  `大雄宝殿 (daxiong)`
  - `大雄宝殿 (daxiong)`  --[west]-->  `珍楼 (zhenlou1)`
  - `珍楼 (zhenlou1)`  --[up]-->  `珍楼 (zhenlou2)`

