# biqiu 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    liu4["柳林坡 (liu4)"]
    jie11["街坊 (jie11)"]
    dongmen["峒门 (dongmen)"]
    da["大殿 (da)"]
    jie2["街坊 (jie2)"]
    jie7["街坊 (jie7)"]
    yang3["杨树 (yang3)"]
    liu3["柳林坡 (liu3)"]
    dong["清华洞 (dong)"]
    yang5["杨树 (yang5)"]
    jinting["金亭馆 (jinting)"]
    nanmen["曩门 (nanmen)"]
    zhaomen["朝门 (zhaomen)"]
    zhai2["宅院 (zhai2)"]
    zhai1["宅院 (zhai1)"]
    liu2["柳林坡 (liu2)"]
    jie6["街坊 (jie6)"]
    jie1["街坊 (jie1)"]
    jie12["街坊 (jie12)"]
    niurou["牛肉馆 (niurou)"]
    yang2["杨树 (yang2)"]
    lin5["林道 (lin5)"]
    jie3["街坊 (jie3)"]
    ximen["阋门 (ximen)"]
    xibei["溪北 (xibei)"]
    lin3["林道 (lin3)"]
    xinan["溪南 (xinan)"]
    jie9["街坊 (jie9)"]
    lin1["林道 (lin1)"]
    maowu["茅屋 (maowu)"]
    yang4["杨树 (yang4)"]
    jie5["街坊 (jie5)"]
    lin7["林道 (lin7)"]
    lin6["林道 (lin6)"]
    jie10["街坊 (jie10)"]
    yu["玉殿 (yu)"]
    xiaozi["小子场 (xiaozi)"]
    bao["宝殿 (bao)"]
    liu1["柳林坡 (liu1)"]
    jie4["街坊 (jie4)"]
    jinqi["金器店 (jinqi)"]
    daochang["佛道场 (daochang)"]
    yang1["杨树 (yang1)"]
    zhuang["清华庄 (zhuang)"]
    caipu["彩铺 (caipu)"]
    lin2["林道 (lin2)"]
    lin4["林道 (lin4)"]
    guan["官场 (guan)"]
    jiulou["酒楼 (jiulou)"]
    jie8["街坊 (jie8)"]
    bao --"e"--> da
    bao --"s"--> yu
    caipu --"n"--> jie3
    da --"e"--> zhaomen
    da --"w"--> bao
    daochang --"e"--> jie11
    dong --"out"--> zhuang
    dongmen --"e"--> lin2
    dongmen --"w"--> jie6
    guan --"ne"--> zhaomen
    jie1 --"e"--> jie2
    jie1 --"sw"--> jie4
    jie10 --"e"--> niurou
    jie10 --"ne"--> jie8
    jie10 --"se"--> jie11
    jie11 --"nw"--> jie10
    jie11 --"se"--> jie12
    jie11 --"w"--> daochang
    jie12 --"nw"--> jie11
    jie12 --"s"--> nanmen
    jie2 --"e"--> jie3
    jie2 --"w"--> jie1
    jie3 --"e"--> jinting
    jie3 --"s"--> caipu
    jie3 --"se"--> jie5
    jie3 --"w"--> jie2
    jie4 --"e"--> zhai1
    jie4 --"ne"--> jie1
    jie4 --"nw"--> jiulou
    jie4 --"s"--> jie7
    jie5 --"e"--> jie6
    jie5 --"nw"--> jie3
    jie5 --"s"--> jie8
    jie6 --"e"--> dongmen
    jie6 --"w"--> jie5
    jie7 --"e"--> zhai2
    jie7 --"n"--> jie4
    jie7 --"s"--> jie9
    jie7 --"w"--> ximen
    jie8 --"n"--> jie5
    jie8 --"sw"--> jie10
    jie9 --"n"--> jie7
    jie9 --"se"--> jinqi
    jie9 --"sw"--> xiaozi
    jinqi --"nw"--> jie9
    jinting --"w"--> jie3
    jiulou --"se"--> jie4
    lin1 --"se"--> lin2
    lin1 --"w"--> dongmen
    lin2 --"nw"--> lin1
    lin3 --"e"--> lin4
    lin4 --"e"--> ximen
    lin4 --"w"--> lin3
    lin5 --"ne"--> nanmen
    lin5 --"s"--> lin6
    lin6 --"n"--> lin5
    lin6 --"sw"--> lin7
    lin7 --"ne"--> lin6
    lin7 --"s"--> liu1
    liu1 --"e"--> liu2
    liu1 --"n"--> lin7
    liu2 --"sw"--> liu3
    liu2 --"w"--> liu1
    liu3 --"ne"--> liu2
    liu3 --"se"--> liu4
    liu4 --"nw"--> liu3
    liu4 --"s"--> xibei
    maowu --"sw"--> yang5
    maowu --"w"--> zhuang
    nanmen --"n"--> jie12
    nanmen --"sw"--> lin5
    niurou --"w"--> jie10
    xiaozi --"ne"--> jie9
    xiaozi --"s"--> zhaomen
    xibei --"n"--> liu4
    xibei --"s"--> xinan
    ximen --"e"--> jie7
    ximen --"w"--> lin4
    xinan --"n"--> xibei
    xinan --"sw"--> zhuang
    yang1 --"e"--> yang2
    yang1 --"se"--> yang3
    yang2 --"e"--> zhuang
    yang2 --"se"--> yang4
    yang2 --"sw"--> yang3
    yang2 --"w"--> yang1
    yang3 --"e"--> yang4
    yang3 --"ne"--> yang2
    yang3 --"nw"--> yang1
    yang4 --"e"--> yang5
    yang4 --"nw"--> yang2
    yang4 --"w"--> yang3
    yang5 --"ne"--> maowu
    yang5 --"w"--> yang4
    yu --"n"--> bao
    zhai1 --"s"--> zhai2
    zhai1 --"w"--> jie4
    zhai2 --"n"--> zhai1
    zhai2 --"w"--> jie7
    zhaomen --"n"--> xiaozi
    zhaomen --"sw"--> guan
    zhaomen --"w"--> da
    zhuang --"e"--> maowu
    zhuang --"ne"--> xinan
    zhuang --"w"--> yang2
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：zhuang （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: zhuang (清华庄)
  - `清华庄 (zhuang)`  --[east]-->  `茅屋 (maowu)`
  - `茅屋 (maowu)`  --[southwest]-->  `杨树 (yang5)`
  - `杨树 (yang5)`  --[west]-->  `杨树 (yang4)`
  - `杨树 (yang4)`  --[northwest]-->  `杨树 (yang2)`
  - `杨树 (yang2)`  --[southwest]-->  `杨树 (yang3)`
  - `杨树 (yang3)`  --[northwest]-->  `杨树 (yang1)`
  - `杨树 (yang1)`  --[east]-->  `杨树 (yang2)`
  - `杨树 (yang2)`  --[east]-->  `清华庄 (zhuang)`
  - `清华庄 (zhuang)`  --[northeast]-->  `溪南 (xinan)`
  - `溪南 (xinan)`  --[north]-->  `溪北 (xibei)`
  - `溪北 (xibei)`  --[north]-->  `柳林坡 (liu4)`
  - `柳林坡 (liu4)`  --[northwest]-->  `柳林坡 (liu3)`
  - `柳林坡 (liu3)`  --[northeast]-->  `柳林坡 (liu2)`
  - `柳林坡 (liu2)`  --[west]-->  `柳林坡 (liu1)`
  - `柳林坡 (liu1)`  --[north]-->  `林道 (lin7)`
  - `林道 (lin7)`  --[northeast]-->  `林道 (lin6)`
  - `林道 (lin6)`  --[north]-->  `林道 (lin5)`
  - `林道 (lin5)`  --[northeast]-->  `曩门 (nanmen)`
  - `曩门 (nanmen)`  --[north]-->  `街坊 (jie12)`
  - `街坊 (jie12)`  --[northwest]-->  `街坊 (jie11)`
  - `街坊 (jie11)`  --[northwest]-->  `街坊 (jie10)`
  - `街坊 (jie10)`  --[east]-->  `牛肉馆 (niurou)`
  - `牛肉馆 (niurou)`  --[west]-->  `街坊 (jie10)`
  - `街坊 (jie10)`  --[northeast]-->  `街坊 (jie8)`
  - `街坊 (jie8)`  --[north]-->  `街坊 (jie5)`
  - `街坊 (jie5)`  --[east]-->  `街坊 (jie6)`
  - `街坊 (jie6)`  --[east]-->  `峒门 (dongmen)`
  - `峒门 (dongmen)`  --[east]-->  `林道 (lin2)`
  - `林道 (lin2)`  --[northwest]-->  `林道 (lin1)`
  - `林道 (lin1)`  --[west]-->  `峒门 (dongmen)`
  - `峒门 (dongmen)`  --[west]-->  `街坊 (jie6)`
  - `街坊 (jie6)`  --[west]-->  `街坊 (jie5)`
  - `街坊 (jie5)`  --[northwest]-->  `街坊 (jie3)`
  - `街坊 (jie3)`  --[east]-->  `金亭馆 (jinting)`
  - `金亭馆 (jinting)`  --[west]-->  `街坊 (jie3)`
  - `街坊 (jie3)`  --[south]-->  `彩铺 (caipu)`
  - `彩铺 (caipu)`  --[north]-->  `街坊 (jie3)`
  - `街坊 (jie3)`  --[west]-->  `街坊 (jie2)`
  - `街坊 (jie2)`  --[west]-->  `街坊 (jie1)`
  - `街坊 (jie1)`  --[southwest]-->  `街坊 (jie4)`
  - `街坊 (jie4)`  --[east]-->  `宅院 (zhai1)`
  - `宅院 (zhai1)`  --[south]-->  `宅院 (zhai2)`
  - `宅院 (zhai2)`  --[west]-->  `街坊 (jie7)`
  - `街坊 (jie7)`  --[south]-->  `街坊 (jie9)`
  - `街坊 (jie9)`  --[southeast]-->  `金器店 (jinqi)`
  - `金器店 (jinqi)`  --[northwest]-->  `街坊 (jie9)`
  - `街坊 (jie9)`  --[southwest]-->  `小子场 (xiaozi)`
  - `小子场 (xiaozi)`  --[south]-->  `朝门 (zhaomen)`
  - `朝门 (zhaomen)`  --[southwest]-->  `官场 (guan)`
  - `官场 (guan)`  --[northeast]-->  `朝门 (zhaomen)`
  - `朝门 (zhaomen)`  --[west]-->  `大殿 (da)`
  - `大殿 (da)`  --[west]-->  `宝殿 (bao)`
  - `宝殿 (bao)`  --[south]-->  `玉殿 (yu)`
  - `玉殿 (yu)`  --[north]-->  `宝殿 (bao)`
  - `宝殿 (bao)`  --[east]-->  `大殿 (da)`
  - `大殿 (da)`  --[east]-->  `朝门 (zhaomen)`
  - `朝门 (zhaomen)`  --[north]-->  `小子场 (xiaozi)`
  - `小子场 (xiaozi)`  --[northeast]-->  `街坊 (jie9)`
  - `街坊 (jie9)`  --[north]-->  `街坊 (jie7)`
  - `街坊 (jie7)`  --[west]-->  `阋门 (ximen)`
  - `阋门 (ximen)`  --[west]-->  `林道 (lin4)`
  - `林道 (lin4)`  --[west]-->  `林道 (lin3)`
  - `林道 (lin3)`  --[east]-->  `林道 (lin4)`
  - `林道 (lin4)`  --[east]-->  `阋门 (ximen)`
  - `阋门 (ximen)`  --[east]-->  `街坊 (jie7)`
  - `街坊 (jie7)`  --[north]-->  `街坊 (jie4)`
  - `街坊 (jie4)`  --[northwest]-->  `酒楼 (jiulou)`
  - `酒楼 (jiulou)`  --[southeast]-->  `街坊 (jie4)`
  - `街坊 (jie4)`  --[northeast]-->  `街坊 (jie1)`
  - `街坊 (jie1)`  --[east]-->  `街坊 (jie2)`
  - `街坊 (jie2)`  --[east]-->  `街坊 (jie3)`
  - `街坊 (jie3)`  --[southeast]-->  `街坊 (jie5)`
  - `街坊 (jie5)`  --[south]-->  `街坊 (jie8)`
  - `街坊 (jie8)`  --[southwest]-->  `街坊 (jie10)`
  - `街坊 (jie10)`  --[southeast]-->  `街坊 (jie11)`
  - `街坊 (jie11)`  --[west]-->  `佛道场 (daochang)`

### 段落 2
- **起点**: dong (清华洞)
- **路径**: 孤立节点或已访问。

