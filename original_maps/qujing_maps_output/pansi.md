# pansi 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    qianhua["千花洞 (qianhua)"]
    jiandi4["涧底 (jiandi4)"]
    qiaolin6["乔林 (qiaolin6)"]
    dongnei["洞内 (dongnei)"]
    shandao1["山道 (shandao1)"]
    bixi4["碧溪 (bixi4)"]
    ling7["岭道 (ling7)"]
    muxiang["木香亭 (muxiang)"]
    menqiang["门墙 (menqiang)"]
    ling5["岭道 (ling5)"]
    bixi2["碧溪 (bixi2)"]
    jiandi2["涧底 (jiandi2)"]
    ling1["岭道 (ling1)"]
    wunei["屋内 (wunei)"]
    ling6["岭道 (ling6)"]
    jiankou1["涧口 (jiankou1)"]
    huajian2["花涧 (huajian2)"]
    yuanwai1["院外 (yuanwai1)"]
    ling2["岭道 (ling2)"]
    shitou["石头门 (shitou)"]
    qiaolin3["乔林 (qiaolin3)"]
    huajian1["花涧 (huajian1)"]
    bixi1["碧溪 (bixi1)"]
    ling4["岭道 (ling4)"]
    ke["客房 (ke)"]
    shiqiao["石桥 (shiqiao)"]
    nanpo["南坡 (nanpo)"]
    chulang["厨廊 (chulang)"]
    maowu["茅屋 (maowu)"]
    pian["偏房 (pian)"]
    shiyuan["石院 (shiyuan)"]
    shandao2["山道 (shandao2)"]
    qiaolin1["乔林 (qiaolin1)"]
    qiaolin4["乔林 (qiaolin4)"]
    jiandi6["涧底 (jiandi6)"]
    cha["茶房 (cha)"]
    shandao3["山道 (shandao3)"]
    ling3["岭道 (ling3)"]
    qiaolin2["乔林 (qiaolin2)"]
    qiaolin5["乔林 (qiaolin5)"]
    menqian["门前 (menqian)"]
    bixi6["碧溪 (bixi6)"]
    shidong["石洞 (shidong)"]
    shandao4["山道 (shandao4)"]
    yuannei["院内 (yuannei)"]
    yuanwai2["院外 (yuanwai2)"]
    jiandi3["涧底 (jiandi3)"]
    jiankou2["涧口 (jiankou2)"]
    jiandi5["涧底 (jiandi5)"]
    jiandi["涧底 (jiandi)"]
    chu["厨房 (chu)"]
    bixi3["碧溪 (bixi3)"]
    zheng["正厅 (zheng)"]
    qiaolin7["乔林 (qiaolin7)"]
    zhuogou["濯垢泉 (zhuogou)"]
    shiwu["石屋 (shiwu)"]
    bixi5["碧溪 (bixi5)"]
    bixi1 --"e"--> bixi2
    bixi1 --"sw"--> shiwu
    bixi2 --"se"--> bixi3
    bixi2 --"w"--> bixi1
    bixi3 --"nw"--> bixi2
    bixi3 --"s"--> bixi6
    bixi4 --"e"--> bixi5
    bixi4 --"nw"--> shiwu
    bixi5 --"e"--> bixi6
    bixi5 --"w"--> bixi4
    bixi6 --"n"--> bixi3
    bixi6 --"w"--> bixi5
    cha --"ne"--> chu
    cha --"s"--> ke
    cha --"w"--> zheng
    chu --"sw"--> cha
    chulang --"e"--> shiyuan
    dongnei --"ne"--> shidong
    huajian1 --"e"--> shiwu
    huajian1 --"sw"--> huajian2
    huajian2 --"n"--> qianhua
    huajian2 --"ne"--> huajian1
    jiandi --"down"--> jiandi2
    jiandi --"wu"--> jiankou1
    jiandi2 --"down"--> jiandi3
    jiandi2 --"up"--> jiandi
    jiandi3 --"down"--> jiandi4
    jiandi3 --"up"--> jiandi2
    jiandi4 --"down"--> jiandi5
    jiandi4 --"up"--> jiandi3
    jiandi5 --"down"--> jiandi6
    jiandi5 --"up"--> jiandi4
    jiandi6 --"up"--> jiandi5
    jiankou1 --"ed"--> jiandi
    jiankou1 --"wu"--> ling2
    jiankou2 --"e"--> shandao4
    ke --"n"--> cha
    ling1 --"se"--> ling3
    ling2 --"ed"--> jiankou1
    ling2 --"sw"--> ling4
    ling3 --"eu"--> ling4
    ling3 --"nw"--> ling1
    ling4 --"ne"--> ling2
    ling4 --"se"--> qiaolin1
    ling4 --"wd"--> ling3
    ling5 --"sw"--> ling7
    ling6 --"e"--> ling7
    ling6 --"wu"--> qiaolin2
    ling7 --"ne"--> ling5
    ling7 --"w"--> ling6
    maowu --"se"--> shiqiao
    maowu --"w"--> muxiang
    menqian --"e"--> yuannei
    menqian --"nw"--> qiaolin6
    menqiang --"sd"--> zhuogou
    menqiang --"w"--> qiaolin7
    muxiang --"e"--> maowu
    muxiang --"s"--> shitou
    nanpo --"ne"--> qiaolin5
    pian --"e"--> zheng
    qianhua --"nw"--> shandao1
    qianhua --"s"--> huajian2
    qiaolin1 --"nw"--> ling4
    qiaolin1 --"se"--> qiaolin2
    qiaolin2 --"ed"--> ling6
    qiaolin2 --"nw"--> qiaolin1
    qiaolin2 --"se"--> qiaolin4
    qiaolin3 --"e"--> qiaolin4
    qiaolin3 --"sw"--> qiaolin5
    qiaolin3 --"w"--> shiqiao
    qiaolin4 --"nw"--> qiaolin2
    qiaolin4 --"se"--> qiaolin6
    qiaolin4 --"w"--> qiaolin3
    qiaolin5 --"ne"--> qiaolin3
    qiaolin5 --"se"--> qiaolin7
    qiaolin5 --"sw"--> nanpo
    qiaolin6 --"nw"--> qiaolin4
    qiaolin6 --"se"--> menqian
    qiaolin7 --"e"--> menqiang
    qiaolin7 --"nw"--> qiaolin5
    shandao1 --"sd"--> shandao2
    shandao1 --"se"--> qianhua
    shandao2 --"nu"--> shandao1
    shandao2 --"sw"--> shandao3
    shandao3 --"ne"--> shandao2
    shandao3 --"sd"--> shandao4
    shandao4 --"nu"--> shandao3
    shandao4 --"w"--> jiankou2
    shidong --"n"--> shiyuan
    shidong --"sw"--> dongnei
    shiqiao --"e"--> qiaolin3
    shiqiao --"nw"--> maowu
    shitou --"n"--> muxiang
    shitou --"s"--> shiyuan
    shiwu --"enter"--> wunei
    shiwu --"ne"--> bixi1
    shiwu --"se"--> bixi4
    shiwu --"w"--> huajian1
    shiyuan --"n"--> shitou
    shiyuan --"s"--> shidong
    shiyuan --"w"--> chulang
    wunei --"out"--> shiwu
    yuannei --"s"--> zheng
    yuannei --"w"--> menqian
    yuanwai1 --"s"--> yuannei
    yuanwai2 --"s"--> yuannei
    zheng --"e"--> cha
    zheng --"n"--> yuannei
    zheng --"w"--> pian
    zhuogou --"nu"--> menqiang
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：ling1 （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: ling1 (岭道)
  - `岭道 (ling1)`  --[southeast]-->  `岭道 (ling3)`
  - `岭道 (ling3)`  --[eastup]-->  `岭道 (ling4)`
  - `岭道 (ling4)`  --[northeast]-->  `岭道 (ling2)`
  - `岭道 (ling2)`  --[eastdown]-->  `涧口 (jiankou1)`
  - `涧口 (jiankou1)`  --[eastdown]-->  `涧底 (jiandi)`
  - `涧底 (jiandi)`  --[down]-->  `涧底 (jiandi2)`
  - `涧底 (jiandi2)`  --[down]-->  `涧底 (jiandi3)`
  - `涧底 (jiandi3)`  --[down]-->  `涧底 (jiandi4)`
  - `涧底 (jiandi4)`  --[down]-->  `涧底 (jiandi5)`
  - `涧底 (jiandi5)`  --[down]-->  `涧底 (jiandi6)`
  - `涧底 (jiandi6)`  --[up]-->  `涧底 (jiandi5)`
  - `涧底 (jiandi5)`  --[up]-->  `涧底 (jiandi4)`
  - `涧底 (jiandi4)`  --[up]-->  `涧底 (jiandi3)`
  - `涧底 (jiandi3)`  --[up]-->  `涧底 (jiandi2)`
  - `涧底 (jiandi2)`  --[up]-->  `涧底 (jiandi)`
  - `涧底 (jiandi)`  --[westup]-->  `涧口 (jiankou1)`
  - `涧口 (jiankou1)`  --[westup]-->  `岭道 (ling2)`
  - `岭道 (ling2)`  --[southwest]-->  `岭道 (ling4)`
  - `岭道 (ling4)`  --[southeast]-->  `乔林 (qiaolin1)`
  - `乔林 (qiaolin1)`  --[southeast]-->  `乔林 (qiaolin2)`
  - `乔林 (qiaolin2)`  --[eastdown]-->  `岭道 (ling6)`
  - `岭道 (ling6)`  --[east]-->  `岭道 (ling7)`
  - `岭道 (ling7)`  --[northeast]-->  `岭道 (ling5)`
  - `岭道 (ling5)`  --[southwest]-->  `岭道 (ling7)`
  - `岭道 (ling7)`  --[west]-->  `岭道 (ling6)`
  - `岭道 (ling6)`  --[westup]-->  `乔林 (qiaolin2)`
  - `乔林 (qiaolin2)`  --[southeast]-->  `乔林 (qiaolin4)`
  - `乔林 (qiaolin4)`  --[southeast]-->  `乔林 (qiaolin6)`
  - `乔林 (qiaolin6)`  --[southeast]-->  `门前 (menqian)`
  - `门前 (menqian)`  --[east]-->  `院内 (yuannei)`
  - `院内 (yuannei)`  --[south]-->  `正厅 (zheng)`
  - `正厅 (zheng)`  --[east]-->  `茶房 (cha)`
  - `茶房 (cha)`  --[northeast]-->  `厨房 (chu)`
  - `厨房 (chu)`  --[southwest]-->  `茶房 (cha)`
  - `茶房 (cha)`  --[south]-->  `客房 (ke)`
  - `客房 (ke)`  --[north]-->  `茶房 (cha)`
  - `茶房 (cha)`  --[west]-->  `正厅 (zheng)`
  - `正厅 (zheng)`  --[west]-->  `偏房 (pian)`
  - `偏房 (pian)`  --[east]-->  `正厅 (zheng)`
  - `正厅 (zheng)`  --[north]-->  `院内 (yuannei)`
  - `院内 (yuannei)`  --[west]-->  `门前 (menqian)`
  - `门前 (menqian)`  --[northwest]-->  `乔林 (qiaolin6)`
  - `乔林 (qiaolin6)`  --[northwest]-->  `乔林 (qiaolin4)`
  - `乔林 (qiaolin4)`  --[west]-->  `乔林 (qiaolin3)`
  - `乔林 (qiaolin3)`  --[southwest]-->  `乔林 (qiaolin5)`
  - `乔林 (qiaolin5)`  --[southeast]-->  `乔林 (qiaolin7)`
  - `乔林 (qiaolin7)`  --[east]-->  `门墙 (menqiang)`
  - `门墙 (menqiang)`  --[southdown]-->  `濯垢泉 (zhuogou)`
  - `濯垢泉 (zhuogou)`  --[northup]-->  `门墙 (menqiang)`
  - `门墙 (menqiang)`  --[west]-->  `乔林 (qiaolin7)`
  - `乔林 (qiaolin7)`  --[northwest]-->  `乔林 (qiaolin5)`
  - `乔林 (qiaolin5)`  --[southwest]-->  `南坡 (nanpo)`
  - `南坡 (nanpo)`  --[northeast]-->  `乔林 (qiaolin5)`
  - `乔林 (qiaolin5)`  --[northeast]-->  `乔林 (qiaolin3)`
  - `乔林 (qiaolin3)`  --[west]-->  `石桥 (shiqiao)`
  - `石桥 (shiqiao)`  --[northwest]-->  `茅屋 (maowu)`
  - `茅屋 (maowu)`  --[west]-->  `木香亭 (muxiang)`
  - `木香亭 (muxiang)`  --[south]-->  `石头门 (shitou)`
  - `石头门 (shitou)`  --[south]-->  `石院 (shiyuan)`
  - `石院 (shiyuan)`  --[south]-->  `石洞 (shidong)`
  - `石洞 (shidong)`  --[southwest]-->  `洞内 (dongnei)`
  - `洞内 (dongnei)`  --[northeast]-->  `石洞 (shidong)`
  - `石洞 (shidong)`  --[north]-->  `石院 (shiyuan)`
  - `石院 (shiyuan)`  --[west]-->  `厨廊 (chulang)`

### 段落 2
- **起点**: bixi1 (碧溪)
  - `碧溪 (bixi1)`  --[east]-->  `碧溪 (bixi2)`
  - `碧溪 (bixi2)`  --[southeast]-->  `碧溪 (bixi3)`
  - `碧溪 (bixi3)`  --[south]-->  `碧溪 (bixi6)`
  - `碧溪 (bixi6)`  --[west]-->  `碧溪 (bixi5)`
  - `碧溪 (bixi5)`  --[west]-->  `碧溪 (bixi4)`
  - `碧溪 (bixi4)`  --[northwest]-->  `石屋 (shiwu)`
  - `石屋 (shiwu)`  --[enter]-->  `屋内 (wunei)`
  - `屋内 (wunei)`  --[out]-->  `石屋 (shiwu)`
  - `石屋 (shiwu)`  --[west]-->  `花涧 (huajian1)`
  - `花涧 (huajian1)`  --[southwest]-->  `花涧 (huajian2)`
  - `花涧 (huajian2)`  --[north]-->  `千花洞 (qianhua)`
  - `千花洞 (qianhua)`  --[northwest]-->  `山道 (shandao1)`
  - `山道 (shandao1)`  --[southdown]-->  `山道 (shandao2)`
  - `山道 (shandao2)`  --[southwest]-->  `山道 (shandao3)`
  - `山道 (shandao3)`  --[southdown]-->  `山道 (shandao4)`
  - `山道 (shandao4)`  --[west]-->  `涧口 (jiankou2)`

### 段落 3
- **起点**: yuanwai1 (院外)
- **路径**: 孤立节点或已访问。

### 段落 4
- **起点**: yuanwai2 (院外)
- **路径**: 孤立节点或已访问。

