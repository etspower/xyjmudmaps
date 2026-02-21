# yuhua 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    da["大王子府 (da)"]
    dianshan["典膳所 (dianshan)"]
    xiaolu11["小路 (xiaolu11)"]
    changshi["长史馆 (changshi)"]
    dayuan["大院 (dayuan)"]
    xiaolu6["小路 (xiaolu6)"]
    tiejiang["铁匠铺 (tiejiang)"]
    xiaojie2["小街 (xiaojie2)"]
    xiaojie7["小街 (xiaojie7)"]
    xiaolu1["小路 (xiaolu1)"]
    menlou["门楼 (menlou)"]
    xiaojie8["小街 (xiaojie8)"]
    xiaojie6["小街 (xiaojie6)"]
    shi1["石墙 (shi1)"]
    er["二王子府 (er)"]
    xiaojie3["小街 (xiaojie3)"]
    xiaojie5["小街 (xiaojie5)"]
    ting["暴纱亭 (ting)"]
    xiaolu9["小路 (xiaolu9)"]
    xiaolu8["小路 (xiaolu8)"]
    fumen["府门 (fumen)"]
    shaoying["哨营 (shaoying)"]
    xiaojie1["小街 (xiaojie1)"]
    xiaolu3["小路 (xiaolu3)"]
    xiaolu5["小路 (xiaolu5)"]
    xiao["小王子府 (xiao)"]
    shenli["审理厅 (shenli)"]
    shi4["石墙 (shi4)"]
    xiaojie4["小街 (xiaojie4)"]
    xiaolu10["小路 (xiaolu10)"]
    shi3["石墙 (shi3)"]
    xiaolu4["小路 (xiaolu4)"]
    shi2["石墙 (shi2)"]
    xiaolu2["小路 (xiaolu2)"]
    xiaojie9["小街 (xiaojie9)"]
    daike["待客馆 (daike)"]
    geguan["歌馆 (geguan)"]
    xiaolu7["小路 (xiaolu7)"]
    zheng["正府 (zheng)"]
    jiulou["酒楼 (jiulou)"]
    changshi --"e"--> xiaojie5
    da --"e"--> er
    da --"w"--> dayuan
    daike --"w"--> xiaojie9
    dayuan --"e"--> da
    dayuan --"n"--> fumen
    dayuan --"s"--> zheng
    dianshan --"n"--> xiaojie8
    er --"e"--> xiao
    er --"w"--> da
    fumen --"n"--> xiaojie7
    fumen --"s"--> dayuan
    geguan --"w"--> xiaojie3
    jiulou --"e"--> xiaojie3
    menlou --"e"--> shi3
    menlou --"n"--> xiaolu11
    menlou --"s"--> xiaojie1
    menlou --"w"--> shi2
    shaoying --"w"--> xiaojie1
    shenli --"n"--> xiaojie6
    shi1 --"e"--> shi2
    shi2 --"e"--> menlou
    shi2 --"w"--> shi1
    shi3 --"e"--> shi4
    shi3 --"w"--> menlou
    shi4 --"w"--> shi3
    tiejiang --"e"--> xiaojie2
    ting --"ne"--> zheng
    xiao --"w"--> er
    xiaojie1 --"e"--> shaoying
    xiaojie1 --"n"--> menlou
    xiaojie1 --"s"--> xiaojie2
    xiaojie2 --"n"--> xiaojie1
    xiaojie2 --"s"--> xiaojie3
    xiaojie2 --"w"--> tiejiang
    xiaojie3 --"e"--> geguan
    xiaojie3 --"n"--> xiaojie2
    xiaojie3 --"s"--> xiaojie4
    xiaojie3 --"w"--> jiulou
    xiaojie4 --"n"--> xiaojie3
    xiaojie4 --"s"--> xiaojie7
    xiaojie5 --"e"--> xiaojie6
    xiaojie5 --"w"--> changshi
    xiaojie6 --"e"--> xiaojie7
    xiaojie6 --"s"--> shenli
    xiaojie6 --"w"--> xiaojie5
    xiaojie7 --"e"--> xiaojie8
    xiaojie7 --"n"--> xiaojie4
    xiaojie7 --"s"--> fumen
    xiaojie7 --"w"--> xiaojie6
    xiaojie8 --"e"--> xiaojie9
    xiaojie8 --"s"--> dianshan
    xiaojie8 --"w"--> xiaojie7
    xiaojie9 --"e"--> daike
    xiaojie9 --"w"--> xiaojie8
    xiaolu1 --"sw"--> xiaolu2
    xiaolu10 --"nw"--> xiaolu8
    xiaolu11 --"n"--> xiaolu9
    xiaolu11 --"s"--> menlou
    xiaolu2 --"ne"--> xiaolu1
    xiaolu2 --"se"--> xiaolu6
    xiaolu3 --"e"--> xiaolu4
    xiaolu4 --"e"--> xiaolu5
    xiaolu4 --"w"--> xiaolu3
    xiaolu5 --"e"--> xiaolu6
    xiaolu5 --"w"--> xiaolu4
    xiaolu6 --"e"--> xiaolu7
    xiaolu6 --"nw"--> xiaolu2
    xiaolu6 --"s"--> xiaolu9
    xiaolu6 --"w"--> xiaolu5
    xiaolu7 --"e"--> xiaolu8
    xiaolu7 --"w"--> xiaolu6
    xiaolu8 --"se"--> xiaolu10
    xiaolu8 --"w"--> xiaolu7
    xiaolu9 --"n"--> xiaolu6
    xiaolu9 --"s"--> xiaolu11
    zheng --"n"--> dayuan
    zheng --"sw"--> ting
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：xiaojie1 （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: xiaojie1 (小街)
  - `小街 (xiaojie1)`  --[east]-->  `哨营 (shaoying)`
  - `哨营 (shaoying)`  --[west]-->  `小街 (xiaojie1)`
  - `小街 (xiaojie1)`  --[north]-->  `门楼 (menlou)`
  - `门楼 (menlou)`  --[east]-->  `石墙 (shi3)`
  - `石墙 (shi3)`  --[east]-->  `石墙 (shi4)`
  - `石墙 (shi4)`  --[west]-->  `石墙 (shi3)`
  - `石墙 (shi3)`  --[west]-->  `门楼 (menlou)`
  - `门楼 (menlou)`  --[north]-->  `小路 (xiaolu11)`
  - `小路 (xiaolu11)`  --[north]-->  `小路 (xiaolu9)`
  - `小路 (xiaolu9)`  --[north]-->  `小路 (xiaolu6)`
  - `小路 (xiaolu6)`  --[east]-->  `小路 (xiaolu7)`
  - `小路 (xiaolu7)`  --[east]-->  `小路 (xiaolu8)`
  - `小路 (xiaolu8)`  --[southeast]-->  `小路 (xiaolu10)`
  - `小路 (xiaolu10)`  --[northwest]-->  `小路 (xiaolu8)`
  - `小路 (xiaolu8)`  --[west]-->  `小路 (xiaolu7)`
  - `小路 (xiaolu7)`  --[west]-->  `小路 (xiaolu6)`
  - `小路 (xiaolu6)`  --[northwest]-->  `小路 (xiaolu2)`
  - `小路 (xiaolu2)`  --[northeast]-->  `小路 (xiaolu1)`
  - `小路 (xiaolu1)`  --[southwest]-->  `小路 (xiaolu2)`
  - `小路 (xiaolu2)`  --[southeast]-->  `小路 (xiaolu6)`
  - `小路 (xiaolu6)`  --[west]-->  `小路 (xiaolu5)`
  - `小路 (xiaolu5)`  --[west]-->  `小路 (xiaolu4)`
  - `小路 (xiaolu4)`  --[west]-->  `小路 (xiaolu3)`
  - `小路 (xiaolu3)`  --[east]-->  `小路 (xiaolu4)`
  - `小路 (xiaolu4)`  --[east]-->  `小路 (xiaolu5)`
  - `小路 (xiaolu5)`  --[east]-->  `小路 (xiaolu6)`
  - `小路 (xiaolu6)`  --[south]-->  `小路 (xiaolu9)`
  - `小路 (xiaolu9)`  --[south]-->  `小路 (xiaolu11)`
  - `小路 (xiaolu11)`  --[south]-->  `门楼 (menlou)`
  - `门楼 (menlou)`  --[west]-->  `石墙 (shi2)`
  - `石墙 (shi2)`  --[west]-->  `石墙 (shi1)`
  - `石墙 (shi1)`  --[east]-->  `石墙 (shi2)`
  - `石墙 (shi2)`  --[east]-->  `门楼 (menlou)`
  - `门楼 (menlou)`  --[south]-->  `小街 (xiaojie1)`
  - `小街 (xiaojie1)`  --[south]-->  `小街 (xiaojie2)`
  - `小街 (xiaojie2)`  --[south]-->  `小街 (xiaojie3)`
  - `小街 (xiaojie3)`  --[east]-->  `歌馆 (geguan)`
  - `歌馆 (geguan)`  --[west]-->  `小街 (xiaojie3)`
  - `小街 (xiaojie3)`  --[south]-->  `小街 (xiaojie4)`
  - `小街 (xiaojie4)`  --[south]-->  `小街 (xiaojie7)`
  - `小街 (xiaojie7)`  --[east]-->  `小街 (xiaojie8)`
  - `小街 (xiaojie8)`  --[east]-->  `小街 (xiaojie9)`
  - `小街 (xiaojie9)`  --[east]-->  `待客馆 (daike)`
  - `待客馆 (daike)`  --[west]-->  `小街 (xiaojie9)`
  - `小街 (xiaojie9)`  --[west]-->  `小街 (xiaojie8)`
  - `小街 (xiaojie8)`  --[south]-->  `典膳所 (dianshan)`
  - `典膳所 (dianshan)`  --[north]-->  `小街 (xiaojie8)`
  - `小街 (xiaojie8)`  --[west]-->  `小街 (xiaojie7)`
  - `小街 (xiaojie7)`  --[south]-->  `府门 (fumen)`
  - `府门 (fumen)`  --[south]-->  `大院 (dayuan)`
  - `大院 (dayuan)`  --[east]-->  `大王子府 (da)`
  - `大王子府 (da)`  --[east]-->  `二王子府 (er)`
  - `二王子府 (er)`  --[east]-->  `小王子府 (xiao)`
  - `小王子府 (xiao)`  --[west]-->  `二王子府 (er)`
  - `二王子府 (er)`  --[west]-->  `大王子府 (da)`
  - `大王子府 (da)`  --[west]-->  `大院 (dayuan)`
  - `大院 (dayuan)`  --[south]-->  `正府 (zheng)`
  - `正府 (zheng)`  --[southwest]-->  `暴纱亭 (ting)`
  - `暴纱亭 (ting)`  --[northeast]-->  `正府 (zheng)`
  - `正府 (zheng)`  --[north]-->  `大院 (dayuan)`
  - `大院 (dayuan)`  --[north]-->  `府门 (fumen)`
  - `府门 (fumen)`  --[north]-->  `小街 (xiaojie7)`
  - `小街 (xiaojie7)`  --[west]-->  `小街 (xiaojie6)`
  - `小街 (xiaojie6)`  --[south]-->  `审理厅 (shenli)`
  - `审理厅 (shenli)`  --[north]-->  `小街 (xiaojie6)`
  - `小街 (xiaojie6)`  --[west]-->  `小街 (xiaojie5)`
  - `小街 (xiaojie5)`  --[west]-->  `长史馆 (changshi)`
  - `长史馆 (changshi)`  --[east]-->  `小街 (xiaojie5)`
  - `小街 (xiaojie5)`  --[east]-->  `小街 (xiaojie6)`
  - `小街 (xiaojie6)`  --[east]-->  `小街 (xiaojie7)`
  - `小街 (xiaojie7)`  --[north]-->  `小街 (xiaojie4)`
  - `小街 (xiaojie4)`  --[north]-->  `小街 (xiaojie3)`
  - `小街 (xiaojie3)`  --[west]-->  `酒楼 (jiulou)`
  - `酒楼 (jiulou)`  --[east]-->  `小街 (xiaojie3)`
  - `小街 (xiaojie3)`  --[north]-->  `小街 (xiaojie2)`
  - `小街 (xiaojie2)`  --[west]-->  `铁匠铺 (tiejiang)`

