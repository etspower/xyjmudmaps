# baoxiang 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    shanb["碗子山 (shanb)"]
    gong4["华清宫 (gong4)"]
    yujie5["白玉阶 (yujie5)"]
    dian1["太极殿 (dian1)"]
    tiandi["天地阁 (tiandi)"]
    dong["波月洞 (dong)"]
    gong6["未央宫 (gong6)"]
    gong1["大明宫 (gong1)"]
    yedu["野渡 (yedu)"]
    dian6["延英殿 (dian6)"]
    dian3["烧香殿 (dian3)"]
    yujie4["白玉阶 (yujie4)"]
    songlin["黑松林 (songlin)"]
    xi1["西城门 (xi1)"]
    bei4["北街 (bei4)"]
    xi2["西街 (xi2)"]
    bei1["北城门 (bei1)"]
    shan3["碗子山 (shan3)"]
    shanc["碗子山 (shanc)"]
    yelu4["野路 (yelu4)"]
    luochi2["漯池 (luochi2)"]
    luochi1["漯池 (luochi1)"]
    yelu7["野路 (yelu7)"]
    xi4["西街 (xi4)"]
    gong3["长乐宫 (gong3)"]
    xi3["西街 (xi3)"]
    yangrou["羊肉馆 (yangrou)"]
    qiao2["云头桥 (qiao2)"]
    shanwan1["山湾 (shanwan1)"]
    gongmen["王宫门 (gongmen)"]
    yujie6["白玉阶 (yujie6)"]
    zhendong["镇东场 (zhendong)"]
    longfeng["龙凤阁 (longfeng)"]
    yujie3["白玉阶 (yujie3)"]
    yelu8["野路 (yelu8)"]
    chaoxing["潮星谷 (chaoxing)"]
    xiqi["锡器铺 (xiqi)"]
    dian4["观文殿 (dian4)"]
    bei2["北街 (bei2)"]
    yujie2["白玉阶 (yujie2)"]
    shan4["碗子山 (shan4)"]
    dian5["宣政殿 (dian5)"]
    yelu1["野路 (yelu1)"]
    shan6["碗子山 (shan6)"]
    dongwai["金塔 (dongwai)"]
    shanwan3["山湾 (shanwan3)"]
    mazhan["马栈 (mazhan)"]
    shan5["碗子山 (shan5)"]
    yelu5["野路 (yelu5)"]
    shanwan2["山湾 (shanwan2)"]
    west["乾元街 (west)"]
    shan2["碗子山 (shan2)"]
    gong2["昭阳宫 (gong2)"]
    shana["碗子山 (shana)"]
    shan1["碗子山 (shan1)"]
    dian2["华盖殿 (dian2)"]
    gong5["建章宫 (gong5)"]
    yujie1["白玉阶 (yujie1)"]
    yelu6["野路 (yelu6)"]
    yelu2["野路 (yelu2)"]
    qiao1["云头桥 (qiao1)"]
    zuofang["小作坊 (zuofang)"]
    yelu3["野路 (yelu3)"]
    bei3["北街 (bei3)"]
    bei1 --"nw"--> yedu
    bei1 --"s"--> bei2
    bei2 --"n"--> bei1
    bei2 --"s"--> bei3
    bei3 --"e"--> zuofang
    bei3 --"n"--> bei2
    bei3 --"s"--> bei4
    bei4 --"e"--> mazhan
    bei4 --"n"--> bei3
    bei4 --"s"--> gongmen
    chaoxing --"w"--> luochi2
    dian1 --"w"--> yujie1
    dian2 --"w"--> yujie2
    dian3 --"w"--> yujie3
    dian4 --"w"--> yujie4
    dian5 --"w"--> yujie5
    dian6 --"w"--> yujie6
    dong --"nw"--> dongwai
    dongwai --"nw"--> songlin
    gong1 --"e"--> yujie1
    gong2 --"e"--> yujie2
    gong3 --"e"--> yujie3
    gong4 --"e"--> yujie4
    gong5 --"e"--> yujie5
    gong6 --"e"--> yujie6
    gongmen --"e"--> zhendong
    gongmen --"n"--> bei4
    gongmen --"s"--> longfeng
    gongmen --"sw"--> xi4
    longfeng --"n"--> gongmen
    longfeng --"su"--> yujie1
    luochi1 --"e"--> luochi2
    luochi1 --"sw"--> shan1
    luochi2 --"e"--> chaoxing
    luochi2 --"w"--> luochi1
    mazhan --"w"--> bei4
    qiao1 --"ne"--> shanwan3
    qiao1 --"s"--> qiao2
    qiao2 --"n"--> qiao1
    qiao2 --"se"--> xi1
    shan1 --"ne"--> luochi1
    shan1 --"sd"--> yelu3
    shan2 --"ed"--> shanwan1
    shan2 --"sd"--> shanwan2
    shan2 --"se"--> shan3
    shan3 --"nw"--> shan2
    shan3 --"se"--> shan5
    shan3 --"sw"--> shan4
    shan4 --"nd"--> shanwan2
    shan4 --"ne"--> shan3
    shan4 --"se"--> shan6
    shan5 --"nw"--> shan3
    shan5 --"s"--> songlin
    shan6 --"nw"--> shan4
    shan6 --"sd"--> shanwan3
    shana --"e"--> luochi2
    shana --"sw"--> shan1
    shanb --"e"--> chaoxing
    shanb --"w"--> luochi1
    shanc --"w"--> luochi2
    shanwan1 --"e"--> yelu4
    shanwan1 --"wu"--> shan2
    shanwan2 --"nu"--> shan2
    shanwan2 --"nw"--> yelu3
    shanwan2 --"su"--> shan4
    shanwan3 --"nu"--> shan6
    shanwan3 --"sw"--> qiao1
    songlin --"n"--> shan5
    songlin --"se"--> dongwai
    tiandi --"nd"--> yujie6
    xi1 --"e"--> xi2
    xi1 --"nw"--> qiao2
    xi2 --"e"--> xi3
    xi2 --"s"--> yangrou
    xi2 --"w"--> xi1
    xi3 --"e"--> xi4
    xi3 --"w"--> xi2
    xi4 --"n"--> xiqi
    xi4 --"ne"--> gongmen
    xi4 --"w"--> xi3
    xiqi --"s"--> xi4
    yangrou --"n"--> xi2
    yedu --"nw"--> yelu5
    yedu --"se"--> bei1
    yelu1 --"se"--> yelu2
    yelu2 --"nw"--> yelu1
    yelu2 --"se"--> yelu3
    yelu3 --"nu"--> shan1
    yelu3 --"nw"--> yelu2
    yelu3 --"se"--> shanwan2
    yelu4 --"e"--> yelu5
    yelu4 --"w"--> shanwan1
    yelu5 --"ne"--> yelu6
    yelu5 --"se"--> yedu
    yelu5 --"w"--> yelu4
    yelu6 --"ne"--> yelu7
    yelu6 --"sw"--> yelu5
    yelu7 --"ne"--> yelu8
    yelu7 --"sw"--> yelu6
    yelu8 --"sw"--> yelu7
    yujie1 --"e"--> dian1
    yujie1 --"nd"--> longfeng
    yujie1 --"su"--> yujie2
    yujie1 --"w"--> gong1
    yujie2 --"e"--> dian2
    yujie2 --"nd"--> yujie1
    yujie2 --"su"--> yujie3
    yujie2 --"w"--> gong2
    yujie3 --"e"--> dian3
    yujie3 --"nd"--> yujie2
    yujie3 --"su"--> yujie4
    yujie3 --"w"--> gong3
    yujie4 --"e"--> dian4
    yujie4 --"nd"--> yujie3
    yujie4 --"su"--> yujie5
    yujie4 --"w"--> gong4
    yujie5 --"e"--> dian5
    yujie5 --"nd"--> yujie4
    yujie5 --"su"--> yujie6
    yujie5 --"w"--> gong5
    yujie6 --"e"--> dian6
    yujie6 --"nd"--> yujie5
    yujie6 --"su"--> tiandi
    yujie6 --"w"--> gong6
    zhendong --"w"--> gongmen
    zuofang --"w"--> bei3
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：bei1 （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: bei1 (北城门)
  - `北城门 (bei1)`  --[northwest]-->  `野渡 (yedu)`
  - `野渡 (yedu)`  --[northwest]-->  `野路 (yelu5)`
  - `野路 (yelu5)`  --[northeast]-->  `野路 (yelu6)`
  - `野路 (yelu6)`  --[northeast]-->  `野路 (yelu7)`
  - `野路 (yelu7)`  --[northeast]-->  `野路 (yelu8)`
  - `野路 (yelu8)`  --[southwest]-->  `野路 (yelu7)`
  - `野路 (yelu7)`  --[southwest]-->  `野路 (yelu6)`
  - `野路 (yelu6)`  --[southwest]-->  `野路 (yelu5)`
  - `野路 (yelu5)`  --[west]-->  `野路 (yelu4)`
  - `野路 (yelu4)`  --[west]-->  `山湾 (shanwan1)`
  - `山湾 (shanwan1)`  --[westup]-->  `碗子山 (shan2)`
  - `碗子山 (shan2)`  --[southdown]-->  `山湾 (shanwan2)`
  - `山湾 (shanwan2)`  --[northwest]-->  `野路 (yelu3)`
  - `野路 (yelu3)`  --[northup]-->  `碗子山 (shan1)`
  - `碗子山 (shan1)`  --[northeast]-->  `漯池 (luochi1)`
  - `漯池 (luochi1)`  --[east]-->  `漯池 (luochi2)`
  - `漯池 (luochi2)`  --[east]-->  `潮星谷 (chaoxing)`
  - `潮星谷 (chaoxing)`  --[west]-->  `漯池 (luochi2)`
  - `漯池 (luochi2)`  --[west]-->  `漯池 (luochi1)`
  - `漯池 (luochi1)`  --[southwest]-->  `碗子山 (shan1)`
  - `碗子山 (shan1)`  --[southdown]-->  `野路 (yelu3)`
  - `野路 (yelu3)`  --[northwest]-->  `野路 (yelu2)`
  - `野路 (yelu2)`  --[northwest]-->  `野路 (yelu1)`
  - `野路 (yelu1)`  --[southeast]-->  `野路 (yelu2)`
  - `野路 (yelu2)`  --[southeast]-->  `野路 (yelu3)`
  - `野路 (yelu3)`  --[southeast]-->  `山湾 (shanwan2)`
  - `山湾 (shanwan2)`  --[southup]-->  `碗子山 (shan4)`
  - `碗子山 (shan4)`  --[northeast]-->  `碗子山 (shan3)`
  - `碗子山 (shan3)`  --[southeast]-->  `碗子山 (shan5)`
  - `碗子山 (shan5)`  --[south]-->  `黑松林 (songlin)`
  - `黑松林 (songlin)`  --[southeast]-->  `金塔 (dongwai)`
  - `金塔 (dongwai)`  --[northwest]-->  `黑松林 (songlin)`
  - `黑松林 (songlin)`  --[north]-->  `碗子山 (shan5)`
  - `碗子山 (shan5)`  --[northwest]-->  `碗子山 (shan3)`
  - `碗子山 (shan3)`  --[southwest]-->  `碗子山 (shan4)`
  - `碗子山 (shan4)`  --[southeast]-->  `碗子山 (shan6)`
  - `碗子山 (shan6)`  --[southdown]-->  `山湾 (shanwan3)`
  - `山湾 (shanwan3)`  --[southwest]-->  `云头桥 (qiao1)`
  - `云头桥 (qiao1)`  --[south]-->  `云头桥 (qiao2)`
  - `云头桥 (qiao2)`  --[southeast]-->  `西城门 (xi1)`
  - `西城门 (xi1)`  --[east]-->  `西街 (xi2)`
  - `西街 (xi2)`  --[east]-->  `西街 (xi3)`
  - `西街 (xi3)`  --[east]-->  `西街 (xi4)`
  - `西街 (xi4)`  --[north]-->  `锡器铺 (xiqi)`
  - `锡器铺 (xiqi)`  --[south]-->  `西街 (xi4)`
  - `西街 (xi4)`  --[northeast]-->  `王宫门 (gongmen)`
  - `王宫门 (gongmen)`  --[east]-->  `镇东场 (zhendong)`
  - `镇东场 (zhendong)`  --[west]-->  `王宫门 (gongmen)`
  - `王宫门 (gongmen)`  --[north]-->  `北街 (bei4)`
  - `北街 (bei4)`  --[east]-->  `马栈 (mazhan)`
  - `马栈 (mazhan)`  --[west]-->  `北街 (bei4)`
  - `北街 (bei4)`  --[north]-->  `北街 (bei3)`
  - `北街 (bei3)`  --[east]-->  `小作坊 (zuofang)`
  - `小作坊 (zuofang)`  --[west]-->  `北街 (bei3)`
  - `北街 (bei3)`  --[north]-->  `北街 (bei2)`
  - `北街 (bei2)`  --[south]-->  `北街 (bei3)`
  - `北街 (bei3)`  --[south]-->  `北街 (bei4)`
  - `北街 (bei4)`  --[south]-->  `王宫门 (gongmen)`
  - `王宫门 (gongmen)`  --[south]-->  `龙凤阁 (longfeng)`

### 段落 2
- **起点**: dian1 (太极殿)
  - `太极殿 (dian1)`  --[west]-->  `白玉阶 (yujie1)`
  - `白玉阶 (yujie1)`  --[southup]-->  `白玉阶 (yujie2)`
  - `白玉阶 (yujie2)`  --[east]-->  `华盖殿 (dian2)`
  - `华盖殿 (dian2)`  --[west]-->  `白玉阶 (yujie2)`
  - `白玉阶 (yujie2)`  --[southup]-->  `白玉阶 (yujie3)`
  - `白玉阶 (yujie3)`  --[east]-->  `烧香殿 (dian3)`
  - `烧香殿 (dian3)`  --[west]-->  `白玉阶 (yujie3)`
  - `白玉阶 (yujie3)`  --[southup]-->  `白玉阶 (yujie4)`
  - `白玉阶 (yujie4)`  --[east]-->  `观文殿 (dian4)`
  - `观文殿 (dian4)`  --[west]-->  `白玉阶 (yujie4)`
  - `白玉阶 (yujie4)`  --[southup]-->  `白玉阶 (yujie5)`
  - `白玉阶 (yujie5)`  --[east]-->  `宣政殿 (dian5)`
  - `宣政殿 (dian5)`  --[west]-->  `白玉阶 (yujie5)`
  - `白玉阶 (yujie5)`  --[southup]-->  `白玉阶 (yujie6)`
  - `白玉阶 (yujie6)`  --[east]-->  `延英殿 (dian6)`
  - `延英殿 (dian6)`  --[west]-->  `白玉阶 (yujie6)`
  - `白玉阶 (yujie6)`  --[southup]-->  `天地阁 (tiandi)`
  - `天地阁 (tiandi)`  --[northdown]-->  `白玉阶 (yujie6)`
  - `白玉阶 (yujie6)`  --[west]-->  `未央宫 (gong6)`
  - `未央宫 (gong6)`  --[east]-->  `白玉阶 (yujie6)`
  - `白玉阶 (yujie6)`  --[northdown]-->  `白玉阶 (yujie5)`
  - `白玉阶 (yujie5)`  --[west]-->  `建章宫 (gong5)`
  - `建章宫 (gong5)`  --[east]-->  `白玉阶 (yujie5)`
  - `白玉阶 (yujie5)`  --[northdown]-->  `白玉阶 (yujie4)`
  - `白玉阶 (yujie4)`  --[west]-->  `华清宫 (gong4)`
  - `华清宫 (gong4)`  --[east]-->  `白玉阶 (yujie4)`
  - `白玉阶 (yujie4)`  --[northdown]-->  `白玉阶 (yujie3)`
  - `白玉阶 (yujie3)`  --[west]-->  `长乐宫 (gong3)`
  - `长乐宫 (gong3)`  --[east]-->  `白玉阶 (yujie3)`
  - `白玉阶 (yujie3)`  --[northdown]-->  `白玉阶 (yujie2)`
  - `白玉阶 (yujie2)`  --[west]-->  `昭阳宫 (gong2)`
  - `昭阳宫 (gong2)`  --[east]-->  `白玉阶 (yujie2)`
  - `白玉阶 (yujie2)`  --[northdown]-->  `白玉阶 (yujie1)`
  - `白玉阶 (yujie1)`  --[west]-->  `大明宫 (gong1)`
  - `大明宫 (gong1)`  --[east]-->  `白玉阶 (yujie1)`
  - `白玉阶 (yujie1)`  --[northdown]-->  `龙凤阁 (longfeng)`
  - `龙凤阁 (longfeng)`  --[north]-->  `王宫门 (gongmen)`
  - `王宫门 (gongmen)`  --[southwest]-->  `西街 (xi4)`
  - `西街 (xi4)`  --[west]-->  `西街 (xi3)`
  - `西街 (xi3)`  --[west]-->  `西街 (xi2)`
  - `西街 (xi2)`  --[south]-->  `羊肉馆 (yangrou)`

### 段落 3
- **起点**: dong (波月洞)
- **路径**: 孤立节点或已访问。

### 段落 4
- **起点**: shana (碗子山)
- **路径**: 孤立节点或已访问。

### 段落 5
- **起点**: shanb (碗子山)
- **路径**: 孤立节点或已访问。

### 段落 6
- **起点**: shanc (碗子山)
- **路径**: 孤立节点或已访问。

### 段落 7
- **起点**: west (乾元街)
- **路径**: 孤立节点或已访问。

