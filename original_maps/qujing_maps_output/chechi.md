# chechi 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    qiang1e["城墙 (qiang1e)"]
    qiang6g["城墙 (qiang6g)"]
    dongmen["东城门 (dongmen)"]
    da["大相府 (da)"]
    fengyun["风云殿 (fengyun)"]
    leiyu["雷雨殿 (leiyu)"]
    qiang3a["城墙 (qiang3a)"]
    houdian["后殿 (houdian)"]
    xiang2["厢房 (xiang2)"]
    feng["凤阁 (feng)"]
    hou["后殿 (hou)"]
    dong["东场 (dong)"]
    gong1c["宫墙 (gong1c)"]
    gong1e["宫墙 (gong1e)"]
    miyuan4["秘院 (miyuan4)"]
    gong2a["宫墙 (gong2a)"]
    hougong1["后宫 (hougong1)"]
    xiang1["厢廊 (xiang1)"]
    zhaomen["朝门 (zhaomen)"]
    jieshi2["街市 (jieshi2)"]
    damo["达摩殿 (damo)"]
    qiang6a["城墙 (qiang6a)"]
    tangchi["汤池 (tangchi)"]
    gong2e["宫墙 (gong2e)"]
    fang["方丈楼 (fang)"]
    dianmen["殿门 (dianmen)"]
    gong5a["宫墙 (gong5a)"]
    qiang1b["城墙 (qiang1b)"]
    xi["西场 (xi)"]
    qiang1g["城墙 (qiang1g)"]
    xiang3["厢房 (xiang3)"]
    tan["坛场 (tan)"]
    jieshi10["街市 (jieshi10)"]
    shatan2["沙滩 (shatan2)"]
    gong5b["宫墙 (gong5b)"]
    gong4e["宫墙 (gong4e)"]
    qiang1f["城墙 (qiang1f)"]
    qiang2a["城墙 (qiang2a)"]
    qiang7a["城墙 (qiang7a)"]
    qiang1d["城墙 (qiang1d)"]
    simen["寺门 (simen)"]
    shutang["书堂 (shutang)"]
    ximen["西城门 (ximen)"]
    sanqing["三清殿 (sanqing)"]
    jieshi5["街市 (jieshi5)"]
    jieshi1["街市 (jieshi1)"]
    miyuan9["秘院 (miyuan9)"]
    banlu1["石板路 (banlu1)"]
    miyuan7["秘院 (miyuan7)"]
    miyuan1["秘院 (miyuan1)"]
    xitai["戏台 (xitai)"]
    jieshi3["街市 (jieshi3)"]
    jingang["金刚殿 (jingang)"]
    gongmen["宫门 (gongmen)"]
    gong5d["宫墙 (gong5d)"]
    jinluan["金銮殿 (jinluan)"]
    gong4a["宫墙 (gong4a)"]
    shanlu1["山路 (shanlu1)"]
    shatan5["沙滩 (shatan5)"]
    miyuan5["秘院 (miyuan5)"]
    qiang1a["城墙 (qiang1a)"]
    gong3a["宫墙 (gong3a)"]
    jieshi8["街市 (jieshi8)"]
    miyuan8["秘院 (miyuan8)"]
    wufeng["五凤楼 (wufeng)"]
    zhong["中场 (zhong)"]
    gong1d["宫墙 (gong1d)"]
    miyuan6["秘院 (miyuan6)"]
    jieshi6["街市 (jieshi6)"]
    qiang7d["城墙 (qiang7d)"]
    ruizhao["瑞兆场 (ruizhao)"]
    cangjing["藏经楼 (cangjing)"]
    zhai["斋房 (zhai)"]
    wugu["五谷轮回 (wugu)"]
    gong3e["宫墙 (gong3e)"]
    shanlu3["山路 (shanlu3)"]
    banlu2["石板路 (banlu2)"]
    qiang7c["城墙 (qiang7c)"]
    gong1a["宫墙 (gong1a)"]
    miyuan3["秘院 (miyuan3)"]
    shatan1["沙滩 (shatan1)"]
    shatan3["沙滩 (shatan3)"]
    beiyuan["北院 (beiyuan)"]
    shanlu2["山路 (shanlu2)"]
    hougong3["后宫 (hougong3)"]
    xiao["小相府 (xiao)"]
    qiang5a["城墙 (qiang5a)"]
    qiang7g["城墙 (qiang7g)"]
    yanhua["烟花院 (yanhua)"]
    gong1b["宫墙 (gong1b)"]
    qiang2g["城墙 (qiang2g)"]
    qiang7b["城墙 (qiang7b)"]
    hougong2["后宫 (hougong2)"]
    qiyu["祈雨场 (qiyu)"]
    jishui["祭水场 (jishui)"]
    qiang7e["城墙 (qiang7e)"]
    caichang["西城菜场 (caichang)"]
    jieshi7["街市 (jieshi7)"]
    qiang1c["城墙 (qiang1c)"]
    gong5e["宫墙 (gong5e)"]
    jiuguan["酒馆 (jiuguan)"]
    zhaifang["斋房 (zhaifang)"]
    jieshi4["街市 (jieshi4)"]
    xinshi["新市口 (xinshi)"]
    qiang3g["城墙 (qiang3g)"]
    miyuan2["秘院 (miyuan2)"]
    shanlu4["山路 (shanlu4)"]
    shatan4["沙滩 (shatan4)"]
    long["龙楼 (long)"]
    taiping["太平场 (taiping)"]
    qiang5g["城墙 (qiang5g)"]
    zheng["正殿 (zheng)"]
    qiang7f["城墙 (qiang7f)"]
    jieshi9["街市 (jieshi9)"]
    banlu1 --"nu"--> dianmen
    banlu1 --"sd"--> banlu2
    banlu2 --"nu"--> banlu1
    banlu2 --"sd"--> qiang7d
    beiyuan --"n"--> zhaifang
    beiyuan --"s"--> jingang
    caichang --"e"--> jieshi4
    caichang --"n"--> jieshi2
    caichang --"s"--> taiping
    caichang --"w"--> jiuguan
    cangjing --"se"--> houdian
    da --"e"--> jieshi3
    damo --"nw"--> jingang
    dianmen --"e"--> wugu
    dianmen --"n"--> sanqing
    dianmen --"sd"--> banlu1
    dianmen --"w"--> zhai
    dong --"e"--> jieshi7
    dong --"w"--> zhong
    dongmen --"n"--> qiang3g
    dongmen --"s"--> qiang5g
    dongmen --"w"--> ruizhao
    fang --"sd"--> hou
    feng --"w"--> jieshi10
    fengyun --"e"--> jinluan
    fengyun --"s"--> jishui
    gong1a --"e"--> gong1b
    gong1a --"s"--> gong2a
    gong1b --"e"--> gong1c
    gong1b --"w"--> gong1a
    gong1c --"e"--> gong1d
    gong1c --"w"--> gong1b
    gong1d --"e"--> gong1e
    gong1d --"w"--> gong1c
    gong1e --"s"--> gong2e
    gong1e --"w"--> gong1d
    gong2a --"n"--> gong1a
    gong2a --"s"--> gong3a
    gong2e --"n"--> gong1e
    gong2e --"s"--> gong3e
    gong3a --"n"--> gong2a
    gong3a --"s"--> gong4a
    gong3e --"n"--> gong2e
    gong3e --"s"--> gong4e
    gong4a --"n"--> gong3a
    gong4a --"s"--> gong5a
    gong4e --"n"--> gong3e
    gong4e --"s"--> gong5e
    gong5a --"e"--> gong5b
    gong5a --"n"--> gong4a
    gong5b --"e"--> gongmen
    gong5b --"w"--> gong5a
    gong5d --"e"--> gong5e
    gong5d --"w"--> gongmen
    gong5e --"n"--> gong4e
    gong5e --"w"--> gong5d
    gongmen --"e"--> gong5d
    gongmen --"n"--> zhaomen
    gongmen --"s"--> zhong
    gongmen --"w"--> gong5b
    hou --"nu"--> fang
    hou --"w"--> zheng
    houdian --"nw"--> cangjing
    houdian --"s"--> sanqing
    hougong1 --"e"--> hougong2
    hougong2 --"e"--> hougong3
    hougong2 --"s"--> jinluan
    hougong2 --"w"--> hougong1
    hougong3 --"w"--> hougong2
    jieshi1 --"s"--> jieshi3
    jieshi1 --"w"--> xiao
    jieshi10 --"e"--> feng
    jieshi10 --"n"--> jieshi9
    jieshi2 --"s"--> caichang
    jieshi2 --"w"--> tangchi
    jieshi3 --"n"--> jieshi1
    jieshi3 --"s"--> xinshi
    jieshi3 --"w"--> da
    jieshi4 --"e"--> jieshi5
    jieshi4 --"w"--> caichang
    jieshi5 --"e"--> xinshi
    jieshi5 --"w"--> jieshi4
    jieshi6 --"e"--> xi
    jieshi6 --"n"--> taiping
    jieshi6 --"s"--> jieshi8
    jieshi6 --"w"--> shutang
    jieshi7 --"n"--> ruizhao
    jieshi7 --"s"--> jieshi9
    jieshi7 --"w"--> dong
    jieshi8 --"n"--> jieshi6
    jieshi8 --"s"--> yanhua
    jieshi8 --"w"--> xitai
    jieshi9 --"e"--> long
    jieshi9 --"n"--> jieshi7
    jieshi9 --"s"--> jieshi10
    jingang --"e"--> zheng
    jingang --"n"--> beiyuan
    jingang --"se"--> damo
    jingang --"w"--> simen
    jinluan --"e"--> leiyu
    jinluan --"n"--> hougong2
    jinluan --"s"--> wufeng
    jinluan --"w"--> fengyun
    jishui --"e"--> tan
    jishui --"n"--> fengyun
    jiuguan --"e"--> caichang
    leiyu --"s"--> qiyu
    leiyu --"w"--> jinluan
    long --"w"--> jieshi9
    miyuan1 --"s"--> cangjing
    miyuan2 --"s"--> cangjing
    miyuan3 --"s"--> cangjing
    miyuan4 --"s"--> cangjing
    miyuan5 --"s"--> cangjing
    miyuan6 --"s"--> cangjing
    miyuan7 --"s"--> cangjing
    miyuan8 --"s"--> cangjing
    miyuan9 --"s"--> cangjing
    qiang1a --"e"--> qiang1b
    qiang1a --"s"--> qiang2a
    qiang1b --"e"--> qiang1c
    qiang1b --"w"--> qiang1a
    qiang1c --"e"--> qiang1d
    qiang1c --"w"--> qiang1b
    qiang1d --"e"--> qiang1e
    qiang1d --"su"--> shanlu1
    qiang1d --"w"--> qiang1c
    qiang1e --"e"--> qiang1f
    qiang1e --"w"--> qiang1d
    qiang1f --"e"--> qiang1g
    qiang1f --"w"--> qiang1e
    qiang1g --"s"--> qiang2g
    qiang1g --"w"--> qiang1f
    qiang2a --"n"--> qiang1a
    qiang2a --"s"--> qiang3a
    qiang2g --"n"--> qiang1g
    qiang2g --"s"--> qiang3g
    qiang3a --"n"--> qiang2a
    qiang3a --"s"--> ximen
    qiang3g --"n"--> qiang2g
    qiang5a --"n"--> ximen
    qiang5a --"s"--> qiang6a
    qiang5g --"n"--> dongmen
    qiang5g --"s"--> qiang6g
    qiang6a --"n"--> qiang5a
    qiang6a --"s"--> qiang7a
    qiang6g --"n"--> qiang5g
    qiang6g --"s"--> qiang7g
    qiang7a --"e"--> qiang7b
    qiang7a --"n"--> qiang6a
    qiang7b --"e"--> qiang7c
    qiang7b --"w"--> qiang7a
    qiang7c --"e"--> qiang7d
    qiang7c --"w"--> qiang7b
    qiang7d --"e"--> qiang7e
    qiang7d --"nu"--> banlu2
    qiang7d --"w"--> qiang7c
    qiang7e --"e"--> qiang7f
    qiang7e --"w"--> qiang7d
    qiang7f --"e"--> qiang7g
    qiang7f --"w"--> qiang7e
    qiang7g --"n"--> qiang6g
    qiang7g --"w"--> qiang7f
    qiyu --"n"--> leiyu
    qiyu --"w"--> tan
    ruizhao --"e"--> dongmen
    ruizhao --"s"--> jieshi7
    sanqing --"n"--> houdian
    sanqing --"ne"--> xiang1
    sanqing --"s"--> dianmen
    shanlu1 --"eu"--> shanlu2
    shanlu1 --"nd"--> qiang1d
    shanlu2 --"sw"--> shanlu3
    shanlu2 --"wd"--> shanlu1
    shanlu3 --"ne"--> shanlu2
    shanlu3 --"su"--> shanlu4
    shanlu4 --"nd"--> shanlu3
    shanlu4 --"se"--> simen
    shatan1 --"w"--> dongmen
    shatan2 --"s"--> shatan3
    shatan3 --"n"--> shatan2
    shatan4 --"e"--> ximen
    shatan4 --"sw"--> shatan5
    shatan5 --"ne"--> shatan4
    shutang --"e"--> jieshi6
    simen --"e"--> jingang
    simen --"nw"--> shanlu4
    taiping --"n"--> caichang
    taiping --"s"--> jieshi6
    taiping --"w"--> ximen
    tan --"e"--> qiyu
    tan --"n"--> wufeng
    tan --"s"--> zhaomen
    tan --"w"--> jishui
    tangchi --"e"--> jieshi2
    wufeng --"n"--> jinluan
    wufeng --"s"--> tan
    wugu --"w"--> dianmen
    xi --"e"--> zhong
    xi --"w"--> jieshi6
    xiang1 --"e"--> xiang2
    xiang1 --"sw"--> sanqing
    xiang2 --"e"--> xiang3
    xiang2 --"w"--> xiang1
    xiang3 --"w"--> xiang2
    xiao --"e"--> jieshi1
    ximen --"e"--> taiping
    ximen --"n"--> qiang3a
    ximen --"s"--> qiang5a
    ximen --"w"--> shatan4
    xinshi --"n"--> jieshi3
    xinshi --"w"--> jieshi5
    xitai --"e"--> jieshi8
    yanhua --"n"--> jieshi8
    zhai --"e"--> dianmen
    zhaifang --"s"--> beiyuan
    zhaomen --"n"--> tan
    zhaomen --"s"--> gongmen
    zheng --"e"--> hou
    zheng --"w"--> jingang
    zhong --"e"--> dong
    zhong --"n"--> gongmen
    zhong --"w"--> xi
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：jieshi1 （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: jieshi1 (街市)
  - `街市 (jieshi1)`  --[south]-->  `街市 (jieshi3)`
  - `街市 (jieshi3)`  --[south]-->  `新市口 (xinshi)`
  - `新市口 (xinshi)`  --[west]-->  `街市 (jieshi5)`
  - `街市 (jieshi5)`  --[west]-->  `街市 (jieshi4)`
  - `街市 (jieshi4)`  --[west]-->  `西城菜场 (caichang)`
  - `西城菜场 (caichang)`  --[north]-->  `街市 (jieshi2)`
  - `街市 (jieshi2)`  --[west]-->  `汤池 (tangchi)`
  - `汤池 (tangchi)`  --[east]-->  `街市 (jieshi2)`
  - `街市 (jieshi2)`  --[south]-->  `西城菜场 (caichang)`
  - `西城菜场 (caichang)`  --[south]-->  `太平场 (taiping)`
  - `太平场 (taiping)`  --[south]-->  `街市 (jieshi6)`
  - `街市 (jieshi6)`  --[east]-->  `西场 (xi)`
  - `西场 (xi)`  --[east]-->  `中场 (zhong)`
  - `中场 (zhong)`  --[east]-->  `东场 (dong)`
  - `东场 (dong)`  --[east]-->  `街市 (jieshi7)`
  - `街市 (jieshi7)`  --[north]-->  `瑞兆场 (ruizhao)`
  - `瑞兆场 (ruizhao)`  --[east]-->  `东城门 (dongmen)`
  - `东城门 (dongmen)`  --[north]-->  `城墙 (qiang3g)`
  - `城墙 (qiang3g)`  --[north]-->  `城墙 (qiang2g)`
  - `城墙 (qiang2g)`  --[north]-->  `城墙 (qiang1g)`
  - `城墙 (qiang1g)`  --[west]-->  `城墙 (qiang1f)`
  - `城墙 (qiang1f)`  --[west]-->  `城墙 (qiang1e)`
  - `城墙 (qiang1e)`  --[west]-->  `城墙 (qiang1d)`
  - `城墙 (qiang1d)`  --[southup]-->  `山路 (shanlu1)`
  - `山路 (shanlu1)`  --[eastup]-->  `山路 (shanlu2)`
  - `山路 (shanlu2)`  --[southwest]-->  `山路 (shanlu3)`
  - `山路 (shanlu3)`  --[southup]-->  `山路 (shanlu4)`
  - `山路 (shanlu4)`  --[southeast]-->  `寺门 (simen)`
  - `寺门 (simen)`  --[east]-->  `金刚殿 (jingang)`
  - `金刚殿 (jingang)`  --[east]-->  `正殿 (zheng)`
  - `正殿 (zheng)`  --[east]-->  `后殿 (hou)`
  - `后殿 (hou)`  --[northup]-->  `方丈楼 (fang)`
  - `方丈楼 (fang)`  --[southdown]-->  `后殿 (hou)`
  - `后殿 (hou)`  --[west]-->  `正殿 (zheng)`
  - `正殿 (zheng)`  --[west]-->  `金刚殿 (jingang)`
  - `金刚殿 (jingang)`  --[north]-->  `北院 (beiyuan)`
  - `北院 (beiyuan)`  --[north]-->  `斋房 (zhaifang)`
  - `斋房 (zhaifang)`  --[south]-->  `北院 (beiyuan)`
  - `北院 (beiyuan)`  --[south]-->  `金刚殿 (jingang)`
  - `金刚殿 (jingang)`  --[southeast]-->  `达摩殿 (damo)`
  - `达摩殿 (damo)`  --[northwest]-->  `金刚殿 (jingang)`
  - `金刚殿 (jingang)`  --[west]-->  `寺门 (simen)`
  - `寺门 (simen)`  --[northwest]-->  `山路 (shanlu4)`
  - `山路 (shanlu4)`  --[northdown]-->  `山路 (shanlu3)`
  - `山路 (shanlu3)`  --[northeast]-->  `山路 (shanlu2)`
  - `山路 (shanlu2)`  --[westdown]-->  `山路 (shanlu1)`
  - `山路 (shanlu1)`  --[northdown]-->  `城墙 (qiang1d)`
  - `城墙 (qiang1d)`  --[west]-->  `城墙 (qiang1c)`
  - `城墙 (qiang1c)`  --[west]-->  `城墙 (qiang1b)`
  - `城墙 (qiang1b)`  --[west]-->  `城墙 (qiang1a)`
  - `城墙 (qiang1a)`  --[south]-->  `城墙 (qiang2a)`
  - `城墙 (qiang2a)`  --[south]-->  `城墙 (qiang3a)`
  - `城墙 (qiang3a)`  --[south]-->  `西城门 (ximen)`
  - `西城门 (ximen)`  --[south]-->  `城墙 (qiang5a)`
  - `城墙 (qiang5a)`  --[south]-->  `城墙 (qiang6a)`
  - `城墙 (qiang6a)`  --[south]-->  `城墙 (qiang7a)`
  - `城墙 (qiang7a)`  --[east]-->  `城墙 (qiang7b)`
  - `城墙 (qiang7b)`  --[east]-->  `城墙 (qiang7c)`
  - `城墙 (qiang7c)`  --[east]-->  `城墙 (qiang7d)`
  - `城墙 (qiang7d)`  --[east]-->  `城墙 (qiang7e)`
  - `城墙 (qiang7e)`  --[east]-->  `城墙 (qiang7f)`
  - `城墙 (qiang7f)`  --[east]-->  `城墙 (qiang7g)`
  - `城墙 (qiang7g)`  --[north]-->  `城墙 (qiang6g)`
  - `城墙 (qiang6g)`  --[north]-->  `城墙 (qiang5g)`
  - `城墙 (qiang5g)`  --[north]-->  `东城门 (dongmen)`
  - `东城门 (dongmen)`  --[west]-->  `瑞兆场 (ruizhao)`
  - `瑞兆场 (ruizhao)`  --[south]-->  `街市 (jieshi7)`
  - `街市 (jieshi7)`  --[south]-->  `街市 (jieshi9)`
  - `街市 (jieshi9)`  --[east]-->  `龙楼 (long)`
  - `龙楼 (long)`  --[west]-->  `街市 (jieshi9)`
  - `街市 (jieshi9)`  --[south]-->  `街市 (jieshi10)`
  - `街市 (jieshi10)`  --[east]-->  `凤阁 (feng)`
  - `凤阁 (feng)`  --[west]-->  `街市 (jieshi10)`
  - `街市 (jieshi10)`  --[north]-->  `街市 (jieshi9)`
  - `街市 (jieshi9)`  --[north]-->  `街市 (jieshi7)`
  - `街市 (jieshi7)`  --[west]-->  `东场 (dong)`
  - `东场 (dong)`  --[west]-->  `中场 (zhong)`
  - `中场 (zhong)`  --[north]-->  `宫门 (gongmen)`
  - `宫门 (gongmen)`  --[east]-->  `宫墙 (gong5d)`
  - `宫墙 (gong5d)`  --[east]-->  `宫墙 (gong5e)`
  - `宫墙 (gong5e)`  --[north]-->  `宫墙 (gong4e)`
  - `宫墙 (gong4e)`  --[north]-->  `宫墙 (gong3e)`
  - `宫墙 (gong3e)`  --[north]-->  `宫墙 (gong2e)`
  - `宫墙 (gong2e)`  --[north]-->  `宫墙 (gong1e)`
  - `宫墙 (gong1e)`  --[west]-->  `宫墙 (gong1d)`
  - `宫墙 (gong1d)`  --[west]-->  `宫墙 (gong1c)`
  - `宫墙 (gong1c)`  --[west]-->  `宫墙 (gong1b)`
  - `宫墙 (gong1b)`  --[west]-->  `宫墙 (gong1a)`
  - `宫墙 (gong1a)`  --[south]-->  `宫墙 (gong2a)`
  - `宫墙 (gong2a)`  --[south]-->  `宫墙 (gong3a)`
  - `宫墙 (gong3a)`  --[south]-->  `宫墙 (gong4a)`
  - `宫墙 (gong4a)`  --[south]-->  `宫墙 (gong5a)`
  - `宫墙 (gong5a)`  --[east]-->  `宫墙 (gong5b)`
  - `宫墙 (gong5b)`  --[east]-->  `宫门 (gongmen)`
  - `宫门 (gongmen)`  --[north]-->  `朝门 (zhaomen)`
  - `朝门 (zhaomen)`  --[north]-->  `坛场 (tan)`
  - `坛场 (tan)`  --[east]-->  `祈雨场 (qiyu)`
  - `祈雨场 (qiyu)`  --[north]-->  `雷雨殿 (leiyu)`
  - `雷雨殿 (leiyu)`  --[west]-->  `金銮殿 (jinluan)`
  - `金銮殿 (jinluan)`  --[north]-->  `后宫 (hougong2)`
  - `后宫 (hougong2)`  --[east]-->  `后宫 (hougong3)`
  - `后宫 (hougong3)`  --[west]-->  `后宫 (hougong2)`
  - `后宫 (hougong2)`  --[west]-->  `后宫 (hougong1)`
  - `后宫 (hougong1)`  --[east]-->  `后宫 (hougong2)`
  - `后宫 (hougong2)`  --[south]-->  `金銮殿 (jinluan)`
  - `金銮殿 (jinluan)`  --[south]-->  `五凤楼 (wufeng)`
  - `五凤楼 (wufeng)`  --[north]-->  `金銮殿 (jinluan)`
  - `金銮殿 (jinluan)`  --[west]-->  `风云殿 (fengyun)`
  - `风云殿 (fengyun)`  --[south]-->  `祭水场 (jishui)`
  - `祭水场 (jishui)`  --[east]-->  `坛场 (tan)`
  - `坛场 (tan)`  --[south]-->  `朝门 (zhaomen)`
  - `朝门 (zhaomen)`  --[south]-->  `宫门 (gongmen)`
  - `宫门 (gongmen)`  --[south]-->  `中场 (zhong)`
  - `中场 (zhong)`  --[west]-->  `西场 (xi)`
  - `西场 (xi)`  --[west]-->  `街市 (jieshi6)`
  - `街市 (jieshi6)`  --[south]-->  `街市 (jieshi8)`
  - `街市 (jieshi8)`  --[south]-->  `烟花院 (yanhua)`
  - `烟花院 (yanhua)`  --[north]-->  `街市 (jieshi8)`
  - `街市 (jieshi8)`  --[west]-->  `戏台 (xitai)`
  - `戏台 (xitai)`  --[east]-->  `街市 (jieshi8)`
  - `街市 (jieshi8)`  --[north]-->  `街市 (jieshi6)`
  - `街市 (jieshi6)`  --[west]-->  `书堂 (shutang)`
  - `书堂 (shutang)`  --[east]-->  `街市 (jieshi6)`
  - `街市 (jieshi6)`  --[north]-->  `太平场 (taiping)`
  - `太平场 (taiping)`  --[west]-->  `西城门 (ximen)`
  - `西城门 (ximen)`  --[west]-->  `沙滩 (shatan4)`
  - `沙滩 (shatan4)`  --[southwest]-->  `沙滩 (shatan5)`
  - `沙滩 (shatan5)`  --[northeast]-->  `沙滩 (shatan4)`
  - `沙滩 (shatan4)`  --[east]-->  `西城门 (ximen)`
  - `西城门 (ximen)`  --[east]-->  `太平场 (taiping)`
  - `太平场 (taiping)`  --[north]-->  `西城菜场 (caichang)`
  - `西城菜场 (caichang)`  --[west]-->  `酒馆 (jiuguan)`
  - `酒馆 (jiuguan)`  --[east]-->  `西城菜场 (caichang)`
  - `西城菜场 (caichang)`  --[east]-->  `街市 (jieshi4)`
  - `街市 (jieshi4)`  --[east]-->  `街市 (jieshi5)`
  - `街市 (jieshi5)`  --[east]-->  `新市口 (xinshi)`
  - `新市口 (xinshi)`  --[north]-->  `街市 (jieshi3)`
  - `街市 (jieshi3)`  --[west]-->  `大相府 (da)`
  - `大相府 (da)`  --[east]-->  `街市 (jieshi3)`
  - `街市 (jieshi3)`  --[north]-->  `街市 (jieshi1)`
  - `街市 (jieshi1)`  --[west]-->  `小相府 (xiao)`
  - `小相府 (xiao)`  --[east]-->  `街市 (jieshi1)`
  - `街市 (jieshi1)`  --[south]-->  `街市 (jieshi3)`
  - `街市 (jieshi3)`  --[south]-->  `新市口 (xinshi)`
  - `新市口 (xinshi)`  --[west]-->  `街市 (jieshi5)`
  - `街市 (jieshi5)`  --[west]-->  `街市 (jieshi4)`
  - `街市 (jieshi4)`  --[west]-->  `西城菜场 (caichang)`
  - `西城菜场 (caichang)`  --[south]-->  `太平场 (taiping)`
  - `太平场 (taiping)`  --[west]-->  `西城门 (ximen)`
  - `西城门 (ximen)`  --[south]-->  `城墙 (qiang5a)`
  - `城墙 (qiang5a)`  --[south]-->  `城墙 (qiang6a)`
  - `城墙 (qiang6a)`  --[south]-->  `城墙 (qiang7a)`
  - `城墙 (qiang7a)`  --[east]-->  `城墙 (qiang7b)`
  - `城墙 (qiang7b)`  --[east]-->  `城墙 (qiang7c)`
  - `城墙 (qiang7c)`  --[east]-->  `城墙 (qiang7d)`
  - `城墙 (qiang7d)`  --[northup]-->  `石板路 (banlu2)`
  - `石板路 (banlu2)`  --[northup]-->  `石板路 (banlu1)`
  - `石板路 (banlu1)`  --[northup]-->  `殿门 (dianmen)`
  - `殿门 (dianmen)`  --[east]-->  `五谷轮回 (wugu)`
  - `五谷轮回 (wugu)`  --[west]-->  `殿门 (dianmen)`
  - `殿门 (dianmen)`  --[north]-->  `三清殿 (sanqing)`
  - `三清殿 (sanqing)`  --[north]-->  `后殿 (houdian)`
  - `后殿 (houdian)`  --[northwest]-->  `藏经楼 (cangjing)`
  - `藏经楼 (cangjing)`  --[southeast]-->  `后殿 (houdian)`
  - `后殿 (houdian)`  --[south]-->  `三清殿 (sanqing)`
  - `三清殿 (sanqing)`  --[northeast]-->  `厢廊 (xiang1)`
  - `厢廊 (xiang1)`  --[east]-->  `厢房 (xiang2)`
  - `厢房 (xiang2)`  --[east]-->  `厢房 (xiang3)`
  - `厢房 (xiang3)`  --[west]-->  `厢房 (xiang2)`
  - `厢房 (xiang2)`  --[west]-->  `厢廊 (xiang1)`
  - `厢廊 (xiang1)`  --[southwest]-->  `三清殿 (sanqing)`
  - `三清殿 (sanqing)`  --[south]-->  `殿门 (dianmen)`
  - `殿门 (dianmen)`  --[west]-->  `斋房 (zhai)`

### 段落 2
- **起点**: miyuan1 (秘院)
- **路径**: 孤立节点或已访问。

### 段落 3
- **起点**: miyuan2 (秘院)
- **路径**: 孤立节点或已访问。

### 段落 4
- **起点**: miyuan3 (秘院)
- **路径**: 孤立节点或已访问。

### 段落 5
- **起点**: miyuan4 (秘院)
- **路径**: 孤立节点或已访问。

### 段落 6
- **起点**: miyuan5 (秘院)
- **路径**: 孤立节点或已访问。

### 段落 7
- **起点**: miyuan6 (秘院)
- **路径**: 孤立节点或已访问。

### 段落 8
- **起点**: miyuan7 (秘院)
- **路径**: 孤立节点或已访问。

### 段落 9
- **起点**: miyuan8 (秘院)
- **路径**: 孤立节点或已访问。

### 段落 10
- **起点**: miyuan9 (秘院)
- **路径**: 孤立节点或已访问。

### 段落 11
- **起点**: shatan1 (沙滩)
- **路径**: 孤立节点或已访问。

### 段落 12
- **起点**: shatan2 (沙滩)
  - `沙滩 (shatan2)`  --[south]-->  `沙滩 (shatan3)`

