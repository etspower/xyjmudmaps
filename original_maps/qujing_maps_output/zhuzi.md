# zhuzi 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    mipu["米铺 (mipu)"]
    zhuzi5["朱紫街 (zhuzi5)"]
    zhaoyang["昭阳宫 (zhaoyang)"]
    huitong["会同馆 (huitong)"]
    jiudian["酒店 (jiudian)"]
    tian4["天阳门 (tian4)"]
    beixia4["北霞街 (beixia4)"]
    yuhua["御花园 (yuhua)"]
    xi1["夕林门 (xi1)"]
    zahuo["杂货店 (zahuo)"]
    mianguan["面馆 (mianguan)"]
    xi2["夕林街 (xi2)"]
    dalu1["大路 (dalu1)"]
    housan["后三宫 (housan)"]
    hugong2["护宫河 (hugong2)"]
    zhuzi4["朱紫街 (zhuzi4)"]
    lin5["林中路 (lin5)"]
    gulou["鼓楼 (gulou)"]
    xi4["夕林街 (xi4)"]
    lin3["林中路 (lin3)"]
    xi3["夕林街 (xi3)"]
    xiang["厢房 (xiang)"]
    gongmen["宫门 (gongmen)"]
    lin1["林中路 (lin1)"]
    neiyuan["内院 (neiyuan)"]
    tian3["天阳街 (tian3)"]
    hugong1["护宫河 (hugong1)"]
    zhuzi2["朱紫街 (zhuzi2)"]
    lin6["林中路 (lin6)"]
    mazhan["马栈 (mazhan)"]
    beixia6["北霞街 (beixia6)"]
    zhuzi1["朱紫门 (zhuzi1)"]
    zhuzi3["朱紫街 (zhuzi3)"]
    fanlou["饭楼 (fanlou)"]
    dalu2["大路 (dalu2)"]
    bingying["兵营 (bingying)"]
    beixia5["北霞街 (beixia5)"]
    beixia2["北霞街 (beixia2)"]
    jiekou["街口 (jiekou)"]
    yaopu["药铺 (yaopu)"]
    nei["内宫 (nei)"]
    tian1["天阳街 (tian1)"]
    beixia3["北霞街 (beixia3)"]
    lin2["林中路 (lin2)"]
    chafang["茶房 (chafang)"]
    tian2["天阳街 (tian2)"]
    chu["厨房 (chu)"]
    beixia1["北霞街 (beixia1)"]
    lin4["林中路 (lin4)"]
    douxi["斗蟋馆 (douxi)"]
    zheng["正宫 (zheng)"]
    qian["前宫 (qian)"]
    beixia1 --"e"--> beixia2
    beixia2 --"e"--> beixia3
    beixia2 --"s"--> chafang
    beixia2 --"w"--> beixia1
    beixia3 --"e"--> jiekou
    beixia3 --"w"--> beixia2
    beixia4 --"e"--> beixia5
    beixia4 --"w"--> jiekou
    beixia5 --"e"--> beixia6
    beixia5 --"w"--> beixia4
    beixia6 --"s"--> mazhan
    beixia6 --"w"--> beixia5
    bingying --"w"--> zhuzi5
    chafang --"n"--> beixia2
    chafang --"s"--> xi3
    chu --"w"--> huitong
    dalu1 --"ne"--> lin4
    dalu1 --"s"--> dalu2
    dalu1 --"w"--> lin6
    dalu2 --"n"--> dalu1
    dalu2 --"s"--> zhuzi1
    douxi --"s"--> tian2
    fanlou --"n"--> xi2
    gongmen --"e"--> hugong2
    gongmen --"n"--> zhuzi5
    gongmen --"s"--> qian
    gongmen --"w"--> hugong1
    gulou --"e"--> tian1
    gulou --"n"--> zhuzi3
    gulou --"s"--> zhuzi4
    gulou --"w"--> xi4
    housan --"ne"--> nei
    housan --"nw"--> neiyuan
    housan --"w"--> zhaoyang
    hugong1 --"e"--> gongmen
    hugong2 --"w"--> gongmen
    huitong --"e"--> chu
    huitong --"n"--> tian2
    huitong --"s"--> xiang
    jiekou --"e"--> beixia4
    jiekou --"n"--> zhuzi2
    jiekou --"s"--> zhuzi3
    jiekou --"w"--> beixia3
    jiudian --"s"--> xi2
    lin1 --"se"--> lin2
    lin2 --"nw"--> lin1
    lin2 --"s"--> lin4
    lin3 --"se"--> lin5
    lin4 --"n"--> lin2
    lin4 --"sw"--> dalu1
    lin5 --"e"--> lin6
    lin5 --"nw"--> lin3
    lin6 --"e"--> dalu1
    lin6 --"w"--> lin5
    mazhan --"n"--> beixia6
    mazhan --"s"--> tian3
    mianguan --"e"--> zhuzi3
    mianguan --"s"--> xi4
    mipu --"n"--> xi3
    nei --"sw"--> housan
    nei --"w"--> neiyuan
    neiyuan --"e"--> nei
    neiyuan --"se"--> housan
    qian --"n"--> gongmen
    qian --"s"--> zheng
    qian --"sw"--> yuhua
    tian1 --"e"--> tian2
    tian1 --"n"--> yaopu
    tian1 --"w"--> gulou
    tian2 --"e"--> tian3
    tian2 --"n"--> douxi
    tian2 --"s"--> huitong
    tian2 --"w"--> tian1
    tian3 --"e"--> tian4
    tian3 --"n"--> mazhan
    tian3 --"w"--> tian2
    tian4 --"w"--> tian3
    xi1 --"e"--> xi2
    xi2 --"e"--> xi3
    xi2 --"n"--> jiudian
    xi2 --"s"--> fanlou
    xi2 --"w"--> xi1
    xi3 --"e"--> xi4
    xi3 --"n"--> chafang
    xi3 --"s"--> mipu
    xi3 --"w"--> xi2
    xi4 --"e"--> gulou
    xi4 --"n"--> mianguan
    xi4 --"s"--> zahuo
    xi4 --"w"--> xi3
    xiang --"n"--> huitong
    yaopu --"s"--> tian1
    yuhua --"ne"--> qian
    zahuo --"n"--> xi4
    zhaoyang --"e"--> housan
    zhaoyang --"n"--> zheng
    zheng --"e"--> neiyuan
    zheng --"n"--> qian
    zheng --"s"--> zhaoyang
    zheng --"w"--> yuhua
    zhuzi1 --"n"--> dalu2
    zhuzi1 --"s"--> zhuzi2
    zhuzi2 --"n"--> zhuzi1
    zhuzi2 --"s"--> jiekou
    zhuzi3 --"n"--> jiekou
    zhuzi3 --"s"--> gulou
    zhuzi3 --"w"--> mianguan
    zhuzi4 --"n"--> gulou
    zhuzi4 --"s"--> zhuzi5
    zhuzi5 --"e"--> bingying
    zhuzi5 --"n"--> zhuzi4
    zhuzi5 --"s"--> gongmen
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：zhuzi1 （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: zhuzi1 (朱紫门)
  - `朱紫门 (zhuzi1)`  --[north]-->  `大路 (dalu2)`
  - `大路 (dalu2)`  --[north]-->  `大路 (dalu1)`
  - `大路 (dalu1)`  --[northeast]-->  `林中路 (lin4)`
  - `林中路 (lin4)`  --[north]-->  `林中路 (lin2)`
  - `林中路 (lin2)`  --[northwest]-->  `林中路 (lin1)`
  - `林中路 (lin1)`  --[southeast]-->  `林中路 (lin2)`
  - `林中路 (lin2)`  --[south]-->  `林中路 (lin4)`
  - `林中路 (lin4)`  --[southwest]-->  `大路 (dalu1)`
  - `大路 (dalu1)`  --[west]-->  `林中路 (lin6)`
  - `林中路 (lin6)`  --[west]-->  `林中路 (lin5)`
  - `林中路 (lin5)`  --[northwest]-->  `林中路 (lin3)`
  - `林中路 (lin3)`  --[southeast]-->  `林中路 (lin5)`
  - `林中路 (lin5)`  --[east]-->  `林中路 (lin6)`
  - `林中路 (lin6)`  --[east]-->  `大路 (dalu1)`
  - `大路 (dalu1)`  --[south]-->  `大路 (dalu2)`
  - `大路 (dalu2)`  --[south]-->  `朱紫门 (zhuzi1)`
  - `朱紫门 (zhuzi1)`  --[south]-->  `朱紫街 (zhuzi2)`
  - `朱紫街 (zhuzi2)`  --[south]-->  `街口 (jiekou)`
  - `街口 (jiekou)`  --[east]-->  `北霞街 (beixia4)`
  - `北霞街 (beixia4)`  --[east]-->  `北霞街 (beixia5)`
  - `北霞街 (beixia5)`  --[east]-->  `北霞街 (beixia6)`
  - `北霞街 (beixia6)`  --[south]-->  `马栈 (mazhan)`
  - `马栈 (mazhan)`  --[south]-->  `天阳街 (tian3)`
  - `天阳街 (tian3)`  --[east]-->  `天阳门 (tian4)`
  - `天阳门 (tian4)`  --[west]-->  `天阳街 (tian3)`
  - `天阳街 (tian3)`  --[west]-->  `天阳街 (tian2)`
  - `天阳街 (tian2)`  --[north]-->  `斗蟋馆 (douxi)`
  - `斗蟋馆 (douxi)`  --[south]-->  `天阳街 (tian2)`
  - `天阳街 (tian2)`  --[south]-->  `会同馆 (huitong)`
  - `会同馆 (huitong)`  --[east]-->  `厨房 (chu)`
  - `厨房 (chu)`  --[west]-->  `会同馆 (huitong)`
  - `会同馆 (huitong)`  --[south]-->  `厢房 (xiang)`
  - `厢房 (xiang)`  --[north]-->  `会同馆 (huitong)`
  - `会同馆 (huitong)`  --[north]-->  `天阳街 (tian2)`
  - `天阳街 (tian2)`  --[west]-->  `天阳街 (tian1)`
  - `天阳街 (tian1)`  --[north]-->  `药铺 (yaopu)`
  - `药铺 (yaopu)`  --[south]-->  `天阳街 (tian1)`
  - `天阳街 (tian1)`  --[west]-->  `鼓楼 (gulou)`
  - `鼓楼 (gulou)`  --[north]-->  `朱紫街 (zhuzi3)`
  - `朱紫街 (zhuzi3)`  --[west]-->  `面馆 (mianguan)`
  - `面馆 (mianguan)`  --[south]-->  `夕林街 (xi4)`
  - `夕林街 (xi4)`  --[south]-->  `杂货店 (zahuo)`
  - `杂货店 (zahuo)`  --[north]-->  `夕林街 (xi4)`
  - `夕林街 (xi4)`  --[west]-->  `夕林街 (xi3)`
  - `夕林街 (xi3)`  --[north]-->  `茶房 (chafang)`
  - `茶房 (chafang)`  --[north]-->  `北霞街 (beixia2)`
  - `北霞街 (beixia2)`  --[east]-->  `北霞街 (beixia3)`
  - `北霞街 (beixia3)`  --[west]-->  `北霞街 (beixia2)`
  - `北霞街 (beixia2)`  --[west]-->  `北霞街 (beixia1)`
  - `北霞街 (beixia1)`  --[east]-->  `北霞街 (beixia2)`
  - `北霞街 (beixia2)`  --[south]-->  `茶房 (chafang)`
  - `茶房 (chafang)`  --[south]-->  `夕林街 (xi3)`
  - `夕林街 (xi3)`  --[south]-->  `米铺 (mipu)`
  - `米铺 (mipu)`  --[north]-->  `夕林街 (xi3)`
  - `夕林街 (xi3)`  --[west]-->  `夕林街 (xi2)`
  - `夕林街 (xi2)`  --[north]-->  `酒店 (jiudian)`
  - `酒店 (jiudian)`  --[south]-->  `夕林街 (xi2)`
  - `夕林街 (xi2)`  --[south]-->  `饭楼 (fanlou)`
  - `饭楼 (fanlou)`  --[north]-->  `夕林街 (xi2)`
  - `夕林街 (xi2)`  --[west]-->  `夕林门 (xi1)`
  - `夕林门 (xi1)`  --[east]-->  `夕林街 (xi2)`
  - `夕林街 (xi2)`  --[east]-->  `夕林街 (xi3)`
  - `夕林街 (xi3)`  --[east]-->  `夕林街 (xi4)`
  - `夕林街 (xi4)`  --[east]-->  `鼓楼 (gulou)`
  - `鼓楼 (gulou)`  --[south]-->  `朱紫街 (zhuzi4)`
  - `朱紫街 (zhuzi4)`  --[south]-->  `朱紫街 (zhuzi5)`
  - `朱紫街 (zhuzi5)`  --[east]-->  `兵营 (bingying)`
  - `兵营 (bingying)`  --[west]-->  `朱紫街 (zhuzi5)`
  - `朱紫街 (zhuzi5)`  --[south]-->  `宫门 (gongmen)`
  - `宫门 (gongmen)`  --[east]-->  `护宫河 (hugong2)`
  - `护宫河 (hugong2)`  --[west]-->  `宫门 (gongmen)`
  - `宫门 (gongmen)`  --[south]-->  `前宫 (qian)`
  - `前宫 (qian)`  --[south]-->  `正宫 (zheng)`
  - `正宫 (zheng)`  --[east]-->  `内院 (neiyuan)`
  - `内院 (neiyuan)`  --[east]-->  `内宫 (nei)`
  - `内宫 (nei)`  --[southwest]-->  `后三宫 (housan)`
  - `后三宫 (housan)`  --[west]-->  `昭阳宫 (zhaoyang)`
  - `昭阳宫 (zhaoyang)`  --[north]-->  `正宫 (zheng)`
  - `正宫 (zheng)`  --[west]-->  `御花园 (yuhua)`
  - `御花园 (yuhua)`  --[northeast]-->  `前宫 (qian)`
  - `前宫 (qian)`  --[north]-->  `宫门 (gongmen)`
  - `宫门 (gongmen)`  --[west]-->  `护宫河 (hugong1)`

