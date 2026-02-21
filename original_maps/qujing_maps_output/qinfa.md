# qinfa 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    qiankun["乾坤场 (qiankun)"]
    dalu4["大路 (dalu4)"]
    qingong2["寝宫 (qingong2)"]
    dongmen["东门 (dongmen)"]
    mipu["米铺 (mipu)"]
    nanshi["南市 (nanshi)"]
    dalu11["大路 (dalu11)"]
    jiedao2["街道 (jiedao2)"]
    dalu3["大路 (dalu3)"]
    jiedao4["街道 (jiedao4)"]
    xiaoer["小二店 (xiaoer)"]
    nanmen["南门 (nanmen)"]
    dalu10["大路 (dalu10)"]
    jiedao8["街道 (jiedao8)"]
    jiedao1["街道 (jiedao1)"]
    qingong1["寝宫 (qingong1)"]
    zahuopu["杂货铺 (zahuopu)"]
    dalu12["大路 (dalu12)"]
    jiedao5["街道 (jiedao5)"]
    dalu5["大路 (dalu5)"]
    dalu1["大路 (dalu1)"]
    dalu9["大路 (dalu9)"]
    pihuopu["皮货铺 (pihuopu)"]
    dalu8["大路 (dalu8)"]
    gongmen["宫门 (gongmen)"]
    jiupu["酒铺 (jiupu)"]
    jiedao3["街道 (jiedao3)"]
    jinluan["金銮殿 (jinluan)"]
    tianjing["天井 (tianjing)"]
    dalu6["大路 (dalu6)"]
    wugu["五鼓楼 (wugu)"]
    jiedao7["街道 (jiedao7)"]
    dalu13["大路 (dalu13)"]
    longgong["龙宫 (longgong)"]
    dalu14["大路 (dalu14)"]
    dalu2["大路 (dalu2)"]
    dalu15["大路 (dalu15)"]
    junying["军营 (junying)"]
    jiedao6["街道 (jiedao6)"]
    bupu["布铺 (bupu)"]
    guafu["寡妇店 (guafu)"]
    yaopu["药铺 (yaopu)"]
    beishi["北市 (beishi)"]
    fenggong["凤宫 (fenggong)"]
    zhongshi["中市 (zhongshi)"]
    dalu7["大路 (dalu7)"]
    beishi --"n"--> qiankun
    beishi --"s"--> zhongshi
    bupu --"s"--> jiedao2
    dalu1 --"e"--> dalu2
    dalu1 --"w"--> dongmen
    dalu10 --"e"--> dalu11
    dalu10 --"n"--> nanmen
    dalu10 --"w"--> dalu9
    dalu11 --"e"--> dalu12
    dalu11 --"w"--> dalu10
    dalu12 --"e"--> dalu13
    dalu12 --"w"--> dalu11
    dalu13 --"n"--> dalu6
    dalu13 --"w"--> dalu12
    dalu14 --"e"--> dalu15
    dalu15 --"ne"--> dalu7
    dalu15 --"w"--> dalu14
    dalu2 --"e"--> dalu3
    dalu2 --"s"--> dalu4
    dalu2 --"w"--> dalu1
    dalu3 --"w"--> dalu2
    dalu4 --"n"--> dalu2
    dalu4 --"s"--> dalu5
    dalu5 --"n"--> dalu4
    dalu5 --"s"--> dalu6
    dalu6 --"n"--> dalu5
    dalu6 --"s"--> dalu13
    dalu7 --"e"--> dalu8
    dalu7 --"sw"--> dalu15
    dalu8 --"e"--> dalu9
    dalu8 --"w"--> dalu7
    dalu9 --"e"--> dalu10
    dalu9 --"w"--> dalu8
    dongmen --"e"--> dalu1
    dongmen --"w"--> zhongshi
    fenggong --"n"--> qingong1
    fenggong --"s"--> qingong2
    fenggong --"w"--> longgong
    gongmen --"e"--> jinluan
    gongmen --"n"--> junying
    gongmen --"w"--> qiankun
    guafu --"e"--> jiedao8
    guafu --"w"--> tianjing
    jiedao1 --"e"--> jiedao2
    jiedao1 --"s"--> jiedao3
    jiedao2 --"e"--> qiankun
    jiedao2 --"n"--> bupu
    jiedao2 --"w"--> jiedao1
    jiedao3 --"e"--> jiupu
    jiedao3 --"n"--> jiedao1
    jiedao3 --"s"--> jiedao6
    jiedao4 --"e"--> jiedao5
    jiedao4 --"w"--> pihuopu
    jiedao5 --"e"--> wugu
    jiedao5 --"n"--> yaopu
    jiedao5 --"w"--> jiedao4
    jiedao6 --"e"--> jiedao7
    jiedao6 --"n"--> jiedao3
    jiedao6 --"w"--> wugu
    jiedao7 --"e"--> zhongshi
    jiedao7 --"w"--> jiedao6
    jiedao8 --"e"--> xiaoer
    jiedao8 --"n"--> nanshi
    jiedao8 --"s"--> nanmen
    jiedao8 --"w"--> guafu
    jinluan --"e"--> longgong
    jinluan --"w"--> gongmen
    jiupu --"w"--> jiedao3
    junying --"s"--> gongmen
    longgong --"e"--> fenggong
    longgong --"ne"--> qingong1
    longgong --"se"--> qingong2
    longgong --"w"--> jinluan
    mipu --"n"--> wugu
    nanmen --"n"--> jiedao8
    nanmen --"s"--> dalu10
    nanshi --"n"--> zhongshi
    nanshi --"s"--> jiedao8
    pihuopu --"e"--> jiedao4
    qiankun --"e"--> gongmen
    qiankun --"s"--> zhongshi
    qiankun --"w"--> jiedao2
    qingong1 --"s"--> fenggong
    qingong1 --"sw"--> longgong
    qingong2 --"n"--> fenggong
    qingong2 --"nw"--> longgong
    tianjing --"e"--> guafu
    wugu --"e"--> jiedao6
    wugu --"n"--> zahuopu
    wugu --"s"--> mipu
    wugu --"w"--> jiedao5
    xiaoer --"w"--> jiedao8
    yaopu --"s"--> jiedao5
    zahuopu --"s"--> wugu
    zhongshi --"e"--> dongmen
    zhongshi --"n"--> beishi
    zhongshi --"s"--> nanshi
    zhongshi --"w"--> jiedao7
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：jiedao1 （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: jiedao1 (街道)
  - `街道 (jiedao1)`  --[east]-->  `街道 (jiedao2)`
  - `街道 (jiedao2)`  --[east]-->  `乾坤场 (qiankun)`
  - `乾坤场 (qiankun)`  --[east]-->  `宫门 (gongmen)`
  - `宫门 (gongmen)`  --[east]-->  `金銮殿 (jinluan)`
  - `金銮殿 (jinluan)`  --[east]-->  `龙宫 (longgong)`
  - `龙宫 (longgong)`  --[east]-->  `凤宫 (fenggong)`
  - `凤宫 (fenggong)`  --[north]-->  `寝宫 (qingong1)`
  - `寝宫 (qingong1)`  --[south]-->  `凤宫 (fenggong)`
  - `凤宫 (fenggong)`  --[south]-->  `寝宫 (qingong2)`
  - `寝宫 (qingong2)`  --[northwest]-->  `龙宫 (longgong)`
  - `龙宫 (longgong)`  --[west]-->  `金銮殿 (jinluan)`
  - `金銮殿 (jinluan)`  --[west]-->  `宫门 (gongmen)`
  - `宫门 (gongmen)`  --[north]-->  `军营 (junying)`
  - `军营 (junying)`  --[south]-->  `宫门 (gongmen)`
  - `宫门 (gongmen)`  --[west]-->  `乾坤场 (qiankun)`
  - `乾坤场 (qiankun)`  --[south]-->  `中市 (zhongshi)`
  - `中市 (zhongshi)`  --[east]-->  `东门 (dongmen)`
  - `东门 (dongmen)`  --[east]-->  `大路 (dalu1)`
  - `大路 (dalu1)`  --[east]-->  `大路 (dalu2)`
  - `大路 (dalu2)`  --[east]-->  `大路 (dalu3)`
  - `大路 (dalu3)`  --[west]-->  `大路 (dalu2)`
  - `大路 (dalu2)`  --[south]-->  `大路 (dalu4)`
  - `大路 (dalu4)`  --[south]-->  `大路 (dalu5)`
  - `大路 (dalu5)`  --[south]-->  `大路 (dalu6)`
  - `大路 (dalu6)`  --[south]-->  `大路 (dalu13)`
  - `大路 (dalu13)`  --[west]-->  `大路 (dalu12)`
  - `大路 (dalu12)`  --[west]-->  `大路 (dalu11)`
  - `大路 (dalu11)`  --[west]-->  `大路 (dalu10)`
  - `大路 (dalu10)`  --[north]-->  `南门 (nanmen)`
  - `南门 (nanmen)`  --[north]-->  `街道 (jiedao8)`
  - `街道 (jiedao8)`  --[east]-->  `小二店 (xiaoer)`
  - `小二店 (xiaoer)`  --[west]-->  `街道 (jiedao8)`
  - `街道 (jiedao8)`  --[north]-->  `南市 (nanshi)`
  - `南市 (nanshi)`  --[north]-->  `中市 (zhongshi)`
  - `中市 (zhongshi)`  --[north]-->  `北市 (beishi)`
  - `北市 (beishi)`  --[south]-->  `中市 (zhongshi)`
  - `中市 (zhongshi)`  --[west]-->  `街道 (jiedao7)`
  - `街道 (jiedao7)`  --[west]-->  `街道 (jiedao6)`
  - `街道 (jiedao6)`  --[north]-->  `街道 (jiedao3)`
  - `街道 (jiedao3)`  --[east]-->  `酒铺 (jiupu)`
  - `酒铺 (jiupu)`  --[west]-->  `街道 (jiedao3)`
  - `街道 (jiedao3)`  --[south]-->  `街道 (jiedao6)`
  - `街道 (jiedao6)`  --[west]-->  `五鼓楼 (wugu)`
  - `五鼓楼 (wugu)`  --[north]-->  `杂货铺 (zahuopu)`
  - `杂货铺 (zahuopu)`  --[south]-->  `五鼓楼 (wugu)`
  - `五鼓楼 (wugu)`  --[south]-->  `米铺 (mipu)`
  - `米铺 (mipu)`  --[north]-->  `五鼓楼 (wugu)`
  - `五鼓楼 (wugu)`  --[west]-->  `街道 (jiedao5)`
  - `街道 (jiedao5)`  --[north]-->  `药铺 (yaopu)`
  - `药铺 (yaopu)`  --[south]-->  `街道 (jiedao5)`
  - `街道 (jiedao5)`  --[west]-->  `街道 (jiedao4)`
  - `街道 (jiedao4)`  --[west]-->  `皮货铺 (pihuopu)`
  - `皮货铺 (pihuopu)`  --[east]-->  `街道 (jiedao4)`
  - `街道 (jiedao4)`  --[east]-->  `街道 (jiedao5)`
  - `街道 (jiedao5)`  --[east]-->  `五鼓楼 (wugu)`
  - `五鼓楼 (wugu)`  --[east]-->  `街道 (jiedao6)`
  - `街道 (jiedao6)`  --[north]-->  `街道 (jiedao3)`
  - `街道 (jiedao3)`  --[north]-->  `街道 (jiedao1)`
  - `街道 (jiedao1)`  --[east]-->  `街道 (jiedao2)`
  - `街道 (jiedao2)`  --[north]-->  `布铺 (bupu)`
  - `布铺 (bupu)`  --[south]-->  `街道 (jiedao2)`
  - `街道 (jiedao2)`  --[east]-->  `乾坤场 (qiankun)`
  - `乾坤场 (qiankun)`  --[south]-->  `中市 (zhongshi)`
  - `中市 (zhongshi)`  --[south]-->  `南市 (nanshi)`
  - `南市 (nanshi)`  --[south]-->  `街道 (jiedao8)`
  - `街道 (jiedao8)`  --[west]-->  `寡妇店 (guafu)`
  - `寡妇店 (guafu)`  --[west]-->  `天井 (tianjing)`
  - `天井 (tianjing)`  --[east]-->  `寡妇店 (guafu)`
  - `寡妇店 (guafu)`  --[east]-->  `街道 (jiedao8)`
  - `街道 (jiedao8)`  --[south]-->  `南门 (nanmen)`
  - `南门 (nanmen)`  --[south]-->  `大路 (dalu10)`
  - `大路 (dalu10)`  --[west]-->  `大路 (dalu9)`
  - `大路 (dalu9)`  --[west]-->  `大路 (dalu8)`
  - `大路 (dalu8)`  --[west]-->  `大路 (dalu7)`
  - `大路 (dalu7)`  --[southwest]-->  `大路 (dalu15)`
  - `大路 (dalu15)`  --[west]-->  `大路 (dalu14)`

