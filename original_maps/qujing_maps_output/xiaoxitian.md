# xiaoxitian 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    daxiong["大雄宝殿 (daxiong)"]
    houdian["后殿 (houdian)"]
    chanfang["禅房 (chanfang)"]
    lindao6["林道 (lindao6)"]
    lindao1["林道 (lindao1)"]
    siyuan["寺院 (siyuan)"]
    simen["寺门 (simen)"]
    lindao5["林道 (lindao5)"]
    lindao10["林道 (lindao10)"]
    baoge["宝阁 (baoge)"]
    lindao2["林道 (lindao2)"]
    zhenlou["珍楼 (zhenlou)"]
    lindao3["林道 (lindao3)"]
    lindao4["林道 (lindao4)"]
    lindao11["林道 (lindao11)"]
    lindao8["林道 (lindao8)"]
    lindao7["林道 (lindao7)"]
    caiyuan["菜园 (caiyuan)"]
    lindao9["林道 (lindao9)"]
    baoge --"n"--> daxiong
    caiyuan --"ne"--> siyuan
    caiyuan --"s"--> chanfang
    chanfang --"n"--> caiyuan
    daxiong --"e"--> houdian
    daxiong --"n"--> zhenlou
    daxiong --"s"--> baoge
    daxiong --"w"--> siyuan
    houdian --"w"--> daxiong
    lindao1 --"e"--> lindao2
    lindao1 --"sw"--> lindao8
    lindao10 --"ne"--> lindao3
    lindao10 --"w"--> lindao9
    lindao11 --"nw"--> lindao9
    lindao11 --"se"--> simen
    lindao2 --"s"--> lindao9
    lindao2 --"w"--> lindao1
    lindao3 --"e"--> lindao4
    lindao3 --"sw"--> lindao10
    lindao4 --"e"--> lindao5
    lindao4 --"w"--> lindao3
    lindao5 --"e"--> lindao6
    lindao5 --"w"--> lindao4
    lindao6 --"w"--> lindao5
    lindao7 --"e"--> lindao8
    lindao8 --"ne"--> lindao1
    lindao8 --"w"--> lindao7
    lindao9 --"e"--> lindao10
    lindao9 --"n"--> lindao2
    lindao9 --"se"--> lindao11
    simen --"nw"--> lindao11
    simen --"s"--> siyuan
    siyuan --"e"--> daxiong
    siyuan --"n"--> simen
    siyuan --"sw"--> caiyuan
    zhenlou --"s"--> daxiong
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：simen （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: simen (寺门)
  - `寺门 (simen)`  --[northwest]-->  `林道 (lindao11)`
  - `林道 (lindao11)`  --[northwest]-->  `林道 (lindao9)`
  - `林道 (lindao9)`  --[east]-->  `林道 (lindao10)`
  - `林道 (lindao10)`  --[northeast]-->  `林道 (lindao3)`
  - `林道 (lindao3)`  --[east]-->  `林道 (lindao4)`
  - `林道 (lindao4)`  --[east]-->  `林道 (lindao5)`
  - `林道 (lindao5)`  --[east]-->  `林道 (lindao6)`
  - `林道 (lindao6)`  --[west]-->  `林道 (lindao5)`
  - `林道 (lindao5)`  --[west]-->  `林道 (lindao4)`
  - `林道 (lindao4)`  --[west]-->  `林道 (lindao3)`
  - `林道 (lindao3)`  --[southwest]-->  `林道 (lindao10)`
  - `林道 (lindao10)`  --[west]-->  `林道 (lindao9)`
  - `林道 (lindao9)`  --[north]-->  `林道 (lindao2)`
  - `林道 (lindao2)`  --[west]-->  `林道 (lindao1)`
  - `林道 (lindao1)`  --[southwest]-->  `林道 (lindao8)`
  - `林道 (lindao8)`  --[west]-->  `林道 (lindao7)`
  - `林道 (lindao7)`  --[east]-->  `林道 (lindao8)`
  - `林道 (lindao8)`  --[northeast]-->  `林道 (lindao1)`
  - `林道 (lindao1)`  --[east]-->  `林道 (lindao2)`
  - `林道 (lindao2)`  --[south]-->  `林道 (lindao9)`
  - `林道 (lindao9)`  --[southeast]-->  `林道 (lindao11)`
  - `林道 (lindao11)`  --[southeast]-->  `寺门 (simen)`
  - `寺门 (simen)`  --[south]-->  `寺院 (siyuan)`
  - `寺院 (siyuan)`  --[east]-->  `大雄宝殿 (daxiong)`
  - `大雄宝殿 (daxiong)`  --[east]-->  `后殿 (houdian)`
  - `后殿 (houdian)`  --[west]-->  `大雄宝殿 (daxiong)`
  - `大雄宝殿 (daxiong)`  --[north]-->  `珍楼 (zhenlou)`
  - `珍楼 (zhenlou)`  --[south]-->  `大雄宝殿 (daxiong)`
  - `大雄宝殿 (daxiong)`  --[south]-->  `宝阁 (baoge)`
  - `宝阁 (baoge)`  --[north]-->  `大雄宝殿 (daxiong)`
  - `大雄宝殿 (daxiong)`  --[west]-->  `寺院 (siyuan)`
  - `寺院 (siyuan)`  --[southwest]-->  `菜园 (caiyuan)`
  - `菜园 (caiyuan)`  --[south]-->  `禅房 (chanfang)`

