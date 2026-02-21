# jinping 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    minju4["民居 (minju4)"]
    cunlu3["村路 (cunlu3)"]
    cunlu5["村路 (cunlu5)"]
    xiaolu["小路 (xiaolu)"]
    minju2["民居 (minju2)"]
    jimiao["祭庙 (jimiao)"]
    huayuan1["花园 (huayuan1)"]
    cunlu2["村路 (cunlu2)"]
    cunlu4["村路 (cunlu4)"]
    xiaojie2["小街 (xiaojie2)"]
    xiaojie7["小街 (xiaojie7)"]
    minju1["民居 (minju1)"]
    xiaojie6["小街 (xiaojie6)"]
    qiaobei["桥北 (qiaobei)"]
    shanmen["山门 (shanmen)"]
    cunlu1["村路 (cunlu1)"]
    huayuan3["花园 (huayuan3)"]
    xiaojie3["小街 (xiaojie3)"]
    xiaojie5["小街 (xiaojie5)"]
    fumen["府门 (fumen)"]
    cunlu8["村路 (cunlu8)"]
    zhai["斋房 (zhai)"]
    xiaojie1["小街 (xiaojie1)"]
    minju3["民居 (minju3)"]
    xiaojie4["小街 (xiaojie4)"]
    huayuan2["花园 (huayuan2)"]
    qiao["金灯桥 (qiao)"]
    kedian["客店 (kedian)"]
    cunlu6["村路 (cunlu6)"]
    cunlu7["村路 (cunlu7)"]
    cunlu9["村路 (cunlu9)"]
    qiaonan["桥南 (qiaonan)"]
    zheng["正殿 (zheng)"]
    qian["前殿 (qian)"]
    datang["大堂 (datang)"]
    cunlu1 --"se"--> cunlu2
    cunlu2 --"nw"--> cunlu1
    cunlu2 --"se"--> qiaobei
    cunlu3 --"nw"--> xiaojie7
    cunlu3 --"se"--> cunlu4
    cunlu4 --"nw"--> cunlu3
    cunlu4 --"se"--> cunlu5
    cunlu5 --"nw"--> cunlu4
    cunlu5 --"s"--> cunlu6
    cunlu6 --"eu"--> shanmen
    cunlu6 --"n"--> cunlu5
    cunlu6 --"s"--> cunlu7
    cunlu7 --"n"--> cunlu6
    cunlu7 --"se"--> cunlu8
    cunlu8 --"nw"--> cunlu7
    cunlu8 --"se"--> cunlu9
    cunlu9 --"nw"--> cunlu8
    datang --"n"--> fumen
    fumen --"e"--> xiaojie4
    fumen --"s"--> datang
    huayuan1 --"e"--> huayuan2
    huayuan1 --"s"--> zheng
    huayuan2 --"s"--> huayuan3
    huayuan2 --"w"--> huayuan1
    huayuan3 --"e"--> xiaolu
    huayuan3 --"n"--> huayuan2
    huayuan3 --"w"--> zheng
    jimiao --"w"--> xiaojie2
    kedian --"n"--> xiaojie5
    minju1 --"s"--> xiaojie1
    minju2 --"w"--> xiaojie1
    minju3 --"s"--> xiaojie6
    minju4 --"w"--> xiaojie3
    qian --"e"--> zheng
    qian --"w"--> shanmen
    qiao --"n"--> qiaobei
    qiao --"s"--> qiaonan
    qiaobei --"nw"--> cunlu2
    qiaobei --"s"--> qiao
    qiaonan --"n"--> qiao
    qiaonan --"s"--> xiaojie2
    shanmen --"e"--> qian
    shanmen --"wd"--> cunlu6
    xiaojie1 --"e"--> minju2
    xiaojie1 --"n"--> minju1
    xiaojie1 --"s"--> xiaojie3
    xiaojie2 --"e"--> jimiao
    xiaojie2 --"n"--> qiaonan
    xiaojie2 --"s"--> xiaojie4
    xiaojie3 --"e"--> minju4
    xiaojie3 --"n"--> xiaojie1
    xiaojie3 --"s"--> xiaojie7
    xiaojie4 --"e"--> xiaojie5
    xiaojie4 --"n"--> xiaojie2
    xiaojie4 --"w"--> fumen
    xiaojie5 --"e"--> xiaojie6
    xiaojie5 --"s"--> kedian
    xiaojie5 --"w"--> xiaojie4
    xiaojie6 --"e"--> xiaojie7
    xiaojie6 --"n"--> minju3
    xiaojie6 --"w"--> xiaojie5
    xiaojie7 --"n"--> xiaojie3
    xiaojie7 --"se"--> cunlu3
    xiaojie7 --"w"--> xiaojie6
    xiaolu --"se"--> zhai
    xiaolu --"w"--> huayuan3
    zhai --"nw"--> xiaolu
    zheng --"e"--> huayuan3
    zheng --"n"--> huayuan1
    zheng --"w"--> qian
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：xiaojie1 （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: xiaojie1 (小街)
  - `小街 (xiaojie1)`  --[east]-->  `民居 (minju2)`
  - `民居 (minju2)`  --[west]-->  `小街 (xiaojie1)`
  - `小街 (xiaojie1)`  --[north]-->  `民居 (minju1)`
  - `民居 (minju1)`  --[south]-->  `小街 (xiaojie1)`
  - `小街 (xiaojie1)`  --[south]-->  `小街 (xiaojie3)`
  - `小街 (xiaojie3)`  --[east]-->  `民居 (minju4)`
  - `民居 (minju4)`  --[west]-->  `小街 (xiaojie3)`
  - `小街 (xiaojie3)`  --[south]-->  `小街 (xiaojie7)`
  - `小街 (xiaojie7)`  --[southeast]-->  `村路 (cunlu3)`
  - `村路 (cunlu3)`  --[southeast]-->  `村路 (cunlu4)`
  - `村路 (cunlu4)`  --[southeast]-->  `村路 (cunlu5)`
  - `村路 (cunlu5)`  --[south]-->  `村路 (cunlu6)`
  - `村路 (cunlu6)`  --[eastup]-->  `山门 (shanmen)`
  - `山门 (shanmen)`  --[east]-->  `前殿 (qian)`
  - `前殿 (qian)`  --[east]-->  `正殿 (zheng)`
  - `正殿 (zheng)`  --[east]-->  `花园 (huayuan3)`
  - `花园 (huayuan3)`  --[east]-->  `小路 (xiaolu)`
  - `小路 (xiaolu)`  --[southeast]-->  `斋房 (zhai)`
  - `斋房 (zhai)`  --[northwest]-->  `小路 (xiaolu)`
  - `小路 (xiaolu)`  --[west]-->  `花园 (huayuan3)`
  - `花园 (huayuan3)`  --[north]-->  `花园 (huayuan2)`
  - `花园 (huayuan2)`  --[west]-->  `花园 (huayuan1)`
  - `花园 (huayuan1)`  --[south]-->  `正殿 (zheng)`
  - `正殿 (zheng)`  --[west]-->  `前殿 (qian)`
  - `前殿 (qian)`  --[west]-->  `山门 (shanmen)`
  - `山门 (shanmen)`  --[westdown]-->  `村路 (cunlu6)`
  - `村路 (cunlu6)`  --[south]-->  `村路 (cunlu7)`
  - `村路 (cunlu7)`  --[southeast]-->  `村路 (cunlu8)`
  - `村路 (cunlu8)`  --[southeast]-->  `村路 (cunlu9)`
  - `村路 (cunlu9)`  --[northwest]-->  `村路 (cunlu8)`
  - `村路 (cunlu8)`  --[northwest]-->  `村路 (cunlu7)`
  - `村路 (cunlu7)`  --[north]-->  `村路 (cunlu6)`
  - `村路 (cunlu6)`  --[north]-->  `村路 (cunlu5)`
  - `村路 (cunlu5)`  --[northwest]-->  `村路 (cunlu4)`
  - `村路 (cunlu4)`  --[northwest]-->  `村路 (cunlu3)`
  - `村路 (cunlu3)`  --[northwest]-->  `小街 (xiaojie7)`
  - `小街 (xiaojie7)`  --[west]-->  `小街 (xiaojie6)`
  - `小街 (xiaojie6)`  --[north]-->  `民居 (minju3)`
  - `民居 (minju3)`  --[south]-->  `小街 (xiaojie6)`
  - `小街 (xiaojie6)`  --[west]-->  `小街 (xiaojie5)`
  - `小街 (xiaojie5)`  --[south]-->  `客店 (kedian)`
  - `客店 (kedian)`  --[north]-->  `小街 (xiaojie5)`
  - `小街 (xiaojie5)`  --[west]-->  `小街 (xiaojie4)`
  - `小街 (xiaojie4)`  --[north]-->  `小街 (xiaojie2)`
  - `小街 (xiaojie2)`  --[east]-->  `祭庙 (jimiao)`
  - `祭庙 (jimiao)`  --[west]-->  `小街 (xiaojie2)`
  - `小街 (xiaojie2)`  --[north]-->  `桥南 (qiaonan)`
  - `桥南 (qiaonan)`  --[north]-->  `金灯桥 (qiao)`
  - `金灯桥 (qiao)`  --[north]-->  `桥北 (qiaobei)`
  - `桥北 (qiaobei)`  --[northwest]-->  `村路 (cunlu2)`
  - `村路 (cunlu2)`  --[northwest]-->  `村路 (cunlu1)`
  - `村路 (cunlu1)`  --[southeast]-->  `村路 (cunlu2)`
  - `村路 (cunlu2)`  --[southeast]-->  `桥北 (qiaobei)`
  - `桥北 (qiaobei)`  --[south]-->  `金灯桥 (qiao)`
  - `金灯桥 (qiao)`  --[south]-->  `桥南 (qiaonan)`
  - `桥南 (qiaonan)`  --[south]-->  `小街 (xiaojie2)`
  - `小街 (xiaojie2)`  --[south]-->  `小街 (xiaojie4)`
  - `小街 (xiaojie4)`  --[west]-->  `府门 (fumen)`
  - `府门 (fumen)`  --[south]-->  `大堂 (datang)`

