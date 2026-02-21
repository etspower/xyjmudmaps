# tianzhu 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    dalu4["大路 (dalu4)"]
    jiedao65["街道 (jiedao65)"]
    houyuan["后院 (houyuan)"]
    dongmen["东门 (dongmen)"]
    shoushi["首饰店 (shoushi)"]
    chengyi["成衣店 (chengyi)"]
    jiedao15["街道 (jiedao15)"]
    budao["布道场 (budao)"]
    jiedao61["街道 (jiedao61)"]
    dalu3["大路 (dalu3)"]
    jiedao21["街道 (jiedao21)"]
    zhaoyang["昭阳宫 (zhaoyang)"]
    feng["凤亭 (feng)"]
    jiedao56["街道 (jiedao56)"]
    mafang["马店 (mafang)"]
    jiedao92["街道 (jiedao92)"]
    nanmen["南门 (nanmen)"]
    chanfang["禅房 (chanfang)"]
    jiedao52["街道 (jiedao52)"]
    fang["方丈 (fang)"]
    yuhua["御花园 (yuhua)"]
    shucai["蔬菜市场 (shucai)"]
    jiedao98["街道 (jiedao98)"]
    jiming["鸡鸣关 (jiming)"]
    jiedao57["街道 (jiedao57)"]
    jiedao18["街道 (jiedao18)"]
    dalu5["大路 (dalu5)"]
    dalu1["大路 (dalu1)"]
    shan3["山冈 (shan3)"]
    jiedao16["街道 (jiedao16)"]
    jiedao85["街道 (jiedao85)"]
    yaofang["药房 (yaofang)"]
    jiedao78["街道 (jiedao78)"]
    xiaochi["小吃店 (xiaochi)"]
    siyuan["寺院 (siyuan)"]
    jiedao68["街道 (jiedao68)"]
    ximen["西门 (ximen)"]
    baodian["宝殿 (baodian)"]
    jiedao71["街道 (jiedao71)"]
    wumen["午门 (wumen)"]
    shanmen["山门 (shanmen)"]
    sishu["私塾 (sishu)"]
    jiedao75["街道 (jiedao75)"]
    jiedao48["街道 (jiedao48)"]
    jinluan["金銮殿 (jinluan)"]
    shan4["山冈 (shan4)"]
    guaqian["卦签铺 (guaqian)"]
    jiedao14["街道 (jiedao14)"]
    jiedao45["街道 (jiedao45)"]
    hou2["后宫 (hou2)"]
    jiedao96["街道 (jiedao96)"]
    shuju["书局 (shuju)"]
    jiang["酱房 (jiang)"]
    pidian["皮店 (pidian)"]
    hou4["后宫 (hou4)"]
    jiedao97["街道 (jiedao97)"]
    dangpu["当铺 (dangpu)"]
    hou5["后宫 (hou5)"]
    jiedao17["街道 (jiedao17)"]
    jiedao94["街道 (jiedao94)"]
    shan5["山冈 (shan5)"]
    jiedao28["街道 (jiedao28)"]
    shuifang["水房 (shuifang)"]
    dalu2["大路 (dalu2)"]
    guanglu["光禄寺 (guanglu)"]
    kedian["客店 (kedian)"]
    jiedao88["街道 (jiedao88)"]
    gongyuan["宫院 (gongyuan)"]
    jiedao91["街道 (jiedao91)"]
    xiedian["鞋店 (xiedian)"]
    zhuqi["竹器店 (zhuqi)"]
    jiedao41["街道 (jiedao41)"]
    huapu["花铺 (huapu)"]
    jiedao31["街道 (jiedao31)"]
    jiuguan["酒馆 (jiuguan)"]
    jiedao13["街道 (jiedao13)"]
    zhaifang["斋房 (zhaifang)"]
    shan2["山冈 (shan2)"]
    jiedao11["街道 (jiedao11)"]
    jiedao38["街道 (jiedao38)"]
    guaguo["瓜果店 (guaguo)"]
    jiedao81["街道 (jiedao81)"]
    jiedao53["街道 (jiedao53)"]
    hou1["后宫 (hou1)"]
    shizi["十字街彩楼 (shizi)"]
    shan1["山冈 (shan1)"]
    jiedao12["街道 (jiedao12)"]
    hou3["后宫 (hou3)"]
    baijiao["百脚山麓 (baijiao)"]
    long["龙阁 (long)"]
    budian["布店 (budian)"]
    jiedao95["街道 (jiedao95)"]
    huayi["华夷阁 (huayi)"]
    qian["钱庄 (qian)"]
    maodian["帽店 (maodian)"]
    roupu["肉铺 (roupu)"]
    jiedao93["街道 (jiedao93)"]
    baijiao --"ne"--> shan4
    baijiao --"sw"--> shanmen
    baodian --"e"--> siyuan
    baodian --"se"--> houyuan
    baodian --"w"--> fang
    budao --"e"--> jiedao28
    budian --"s"--> jiedao97
    chanfang --"nw"--> houyuan
    chengyi --"s"--> jiedao96
    dalu1 --"e"--> ximen
    dalu1 --"w"--> dalu3
    dalu2 --"se"--> shan1
    dalu2 --"w"--> dongmen
    dalu3 --"n"--> nanmen
    dalu3 --"s"--> dalu4
    dalu4 --"n"--> dalu3
    dalu4 --"s"--> dalu5
    dalu5 --"n"--> dalu4
    dangpu --"n"--> jiedao96
    dongmen --"e"--> dalu2
    dongmen --"n"--> jiedao48
    dongmen --"s"--> jiedao68
    dongmen --"w"--> jiedao57
    fang --"e"--> baodian
    feng --"n"--> hou4
    feng --"w"--> yuhua
    gongyuan --"e"--> huayi
    gongyuan --"w"--> zhaoyang
    guaguo --"e"--> jiedao65
    guanglu --"e"--> jiedao38
    guaqian --"w"--> jiedao61
    hou1 --"e"--> hou2
    hou2 --"e"--> hou3
    hou2 --"s"--> long
    hou2 --"w"--> hou1
    hou3 --"e"--> hou4
    hou3 --"s"--> yuhua
    hou3 --"w"--> hou2
    hou4 --"e"--> hou5
    hou4 --"s"--> feng
    hou4 --"w"--> hou3
    hou5 --"w"--> hou4
    houyuan --"n"--> siyuan
    houyuan --"nw"--> baodian
    houyuan --"s"--> zhaifang
    huapu --"s"--> jiedao13
    huayi --"w"--> gongyuan
    jiang --"e"--> jiedao71
    jiedao11 --"e"--> jiedao12
    jiedao11 --"s"--> jiedao21
    jiedao12 --"e"--> jiedao13
    jiedao12 --"s"--> jiuguan
    jiedao12 --"w"--> jiedao11
    jiedao13 --"e"--> jiedao14
    jiedao13 --"n"--> huapu
    jiedao13 --"w"--> jiedao12
    jiedao14 --"e"--> jiedao15
    jiedao14 --"w"--> jiedao13
    jiedao15 --"e"--> jiedao16
    jiedao15 --"w"--> jiedao14
    jiedao16 --"e"--> jiedao17
    jiedao16 --"n"--> zhuqi
    jiedao16 --"w"--> jiedao15
    jiedao17 --"e"--> jiedao18
    jiedao17 --"w"--> jiedao16
    jiedao18 --"e"--> sishu
    jiedao18 --"s"--> jiedao28
    jiedao18 --"w"--> jiedao17
    jiedao21 --"e"--> jiuguan
    jiedao21 --"n"--> jiedao11
    jiedao21 --"s"--> jiedao31
    jiedao21 --"w"--> kedian
    jiedao28 --"n"--> jiedao18
    jiedao28 --"s"--> jiedao38
    jiedao28 --"w"--> budao
    jiedao31 --"e"--> yaofang
    jiedao31 --"n"--> jiedao21
    jiedao31 --"s"--> jiedao41
    jiedao38 --"n"--> jiedao28
    jiedao38 --"s"--> jiedao48
    jiedao38 --"w"--> guanglu
    jiedao41 --"n"--> jiedao31
    jiedao41 --"s"--> ximen
    jiedao41 --"w"--> mafang
    jiedao45 --"n"--> wumen
    jiedao45 --"s"--> shizi
    jiedao48 --"n"--> jiedao38
    jiedao48 --"s"--> dongmen
    jiedao52 --"e"--> jiedao53
    jiedao52 --"w"--> ximen
    jiedao53 --"e"--> shizi
    jiedao53 --"n"--> shuju
    jiedao53 --"w"--> jiedao52
    jiedao56 --"e"--> jiedao57
    jiedao56 --"s"--> qian
    jiedao56 --"w"--> shizi
    jiedao57 --"e"--> dongmen
    jiedao57 --"w"--> jiedao56
    jiedao61 --"e"--> guaqian
    jiedao61 --"n"--> ximen
    jiedao61 --"s"--> jiedao71
    jiedao65 --"n"--> shizi
    jiedao65 --"s"--> jiedao75
    jiedao65 --"w"--> guaguo
    jiedao68 --"n"--> dongmen
    jiedao68 --"s"--> jiedao78
    jiedao68 --"w"--> maodian
    jiedao71 --"n"--> jiedao61
    jiedao71 --"s"--> jiedao81
    jiedao71 --"w"--> jiang
    jiedao75 --"e"--> roupu
    jiedao75 --"n"--> jiedao65
    jiedao75 --"s"--> jiedao85
    jiedao75 --"w"--> shucai
    jiedao78 --"n"--> jiedao68
    jiedao78 --"s"--> jiedao88
    jiedao78 --"w"--> xiedian
    jiedao81 --"n"--> jiedao71
    jiedao81 --"s"--> jiedao91
    jiedao81 --"w"--> shuifang
    jiedao85 --"n"--> jiedao75
    jiedao85 --"se"--> jiedao95
    jiedao85 --"sw"--> jiedao94
    jiedao88 --"n"--> jiedao78
    jiedao88 --"s"--> jiedao98
    jiedao91 --"e"--> jiedao92
    jiedao91 --"n"--> jiedao81
    jiedao91 --"s"--> xiaochi
    jiedao92 --"e"--> jiedao93
    jiedao92 --"n"--> pidian
    jiedao92 --"w"--> jiedao91
    jiedao93 --"e"--> jiedao94
    jiedao93 --"s"--> shoushi
    jiedao93 --"w"--> jiedao92
    jiedao94 --"ne"--> jiedao85
    jiedao94 --"se"--> nanmen
    jiedao94 --"w"--> jiedao93
    jiedao95 --"e"--> jiedao96
    jiedao95 --"nw"--> jiedao85
    jiedao95 --"sw"--> nanmen
    jiedao96 --"e"--> jiedao97
    jiedao96 --"n"--> chengyi
    jiedao96 --"s"--> dangpu
    jiedao96 --"w"--> jiedao95
    jiedao97 --"e"--> jiedao98
    jiedao97 --"n"--> budian
    jiedao97 --"w"--> jiedao96
    jiedao98 --"n"--> jiedao88
    jiedao98 --"w"--> jiedao97
    jiming --"n"--> shan1
    jiming --"se"--> shan2
    jinluan --"n"--> yuhua
    jinluan --"s"--> zhaoyang
    jiuguan --"n"--> jiedao12
    jiuguan --"w"--> jiedao21
    kedian --"e"--> jiedao21
    long --"e"--> yuhua
    long --"n"--> hou2
    mafang --"e"--> jiedao41
    maodian --"e"--> jiedao68
    nanmen --"ne"--> jiedao95
    nanmen --"nw"--> jiedao94
    nanmen --"s"--> dalu3
    pidian --"s"--> jiedao92
    qian --"n"--> jiedao56
    roupu --"w"--> jiedao75
    shan1 --"nw"--> dalu2
    shan1 --"s"--> jiming
    shan2 --"nw"--> jiming
    shan2 --"se"--> shan3
    shan3 --"nw"--> shan2
    shan3 --"s"--> shan4
    shan4 --"n"--> shan3
    shan4 --"s"--> shan5
    shan4 --"sw"--> baijiao
    shan5 --"n"--> shan4
    shanmen --"ne"--> baijiao
    shanmen --"s"--> siyuan
    shizi --"e"--> jiedao56
    shizi --"n"--> jiedao45
    shizi --"s"--> jiedao65
    shizi --"w"--> jiedao53
    shoushi --"n"--> jiedao93
    shucai --"e"--> jiedao75
    shuifang --"e"--> jiedao81
    shuju --"s"--> jiedao53
    sishu --"w"--> jiedao18
    siyuan --"n"--> shanmen
    siyuan --"s"--> houyuan
    siyuan --"w"--> baodian
    wumen --"n"--> zhaoyang
    wumen --"s"--> jiedao45
    xiaochi --"n"--> jiedao91
    xiedian --"e"--> jiedao78
    ximen --"e"--> jiedao52
    ximen --"n"--> jiedao41
    ximen --"s"--> jiedao61
    ximen --"w"--> dalu1
    yaofang --"w"--> jiedao31
    yuhua --"e"--> feng
    yuhua --"n"--> hou3
    yuhua --"s"--> jinluan
    yuhua --"w"--> long
    zhaifang --"n"--> houyuan
    zhaoyang --"e"--> gongyuan
    zhaoyang --"n"--> jinluan
    zhaoyang --"s"--> wumen
    zhuqi --"s"--> jiedao16
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：jiedao11 （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: jiedao11 (街道)
  - `街道 (jiedao11)`  --[east]-->  `街道 (jiedao12)`
  - `街道 (jiedao12)`  --[east]-->  `街道 (jiedao13)`
  - `街道 (jiedao13)`  --[east]-->  `街道 (jiedao14)`
  - `街道 (jiedao14)`  --[east]-->  `街道 (jiedao15)`
  - `街道 (jiedao15)`  --[east]-->  `街道 (jiedao16)`
  - `街道 (jiedao16)`  --[east]-->  `街道 (jiedao17)`
  - `街道 (jiedao17)`  --[east]-->  `街道 (jiedao18)`
  - `街道 (jiedao18)`  --[east]-->  `私塾 (sishu)`
  - `私塾 (sishu)`  --[west]-->  `街道 (jiedao18)`
  - `街道 (jiedao18)`  --[south]-->  `街道 (jiedao28)`
  - `街道 (jiedao28)`  --[south]-->  `街道 (jiedao38)`
  - `街道 (jiedao38)`  --[south]-->  `街道 (jiedao48)`
  - `街道 (jiedao48)`  --[south]-->  `东门 (dongmen)`
  - `东门 (dongmen)`  --[east]-->  `大路 (dalu2)`
  - `大路 (dalu2)`  --[southeast]-->  `山冈 (shan1)`
  - `山冈 (shan1)`  --[south]-->  `鸡鸣关 (jiming)`
  - `鸡鸣关 (jiming)`  --[southeast]-->  `山冈 (shan2)`
  - `山冈 (shan2)`  --[southeast]-->  `山冈 (shan3)`
  - `山冈 (shan3)`  --[south]-->  `山冈 (shan4)`
  - `山冈 (shan4)`  --[south]-->  `山冈 (shan5)`
  - `山冈 (shan5)`  --[north]-->  `山冈 (shan4)`
  - `山冈 (shan4)`  --[southwest]-->  `百脚山麓 (baijiao)`
  - `百脚山麓 (baijiao)`  --[southwest]-->  `山门 (shanmen)`
  - `山门 (shanmen)`  --[south]-->  `寺院 (siyuan)`
  - `寺院 (siyuan)`  --[south]-->  `后院 (houyuan)`
  - `后院 (houyuan)`  --[northwest]-->  `宝殿 (baodian)`
  - `宝殿 (baodian)`  --[west]-->  `方丈 (fang)`
  - `方丈 (fang)`  --[east]-->  `宝殿 (baodian)`
  - `宝殿 (baodian)`  --[southeast]-->  `后院 (houyuan)`
  - `后院 (houyuan)`  --[south]-->  `斋房 (zhaifang)`
  - `斋房 (zhaifang)`  --[north]-->  `后院 (houyuan)`
  - `后院 (houyuan)`  --[north]-->  `寺院 (siyuan)`
  - `寺院 (siyuan)`  --[north]-->  `山门 (shanmen)`
  - `山门 (shanmen)`  --[northeast]-->  `百脚山麓 (baijiao)`
  - `百脚山麓 (baijiao)`  --[northeast]-->  `山冈 (shan4)`
  - `山冈 (shan4)`  --[north]-->  `山冈 (shan3)`
  - `山冈 (shan3)`  --[northwest]-->  `山冈 (shan2)`
  - `山冈 (shan2)`  --[northwest]-->  `鸡鸣关 (jiming)`
  - `鸡鸣关 (jiming)`  --[north]-->  `山冈 (shan1)`
  - `山冈 (shan1)`  --[northwest]-->  `大路 (dalu2)`
  - `大路 (dalu2)`  --[west]-->  `东门 (dongmen)`
  - `东门 (dongmen)`  --[south]-->  `街道 (jiedao68)`
  - `街道 (jiedao68)`  --[south]-->  `街道 (jiedao78)`
  - `街道 (jiedao78)`  --[south]-->  `街道 (jiedao88)`
  - `街道 (jiedao88)`  --[south]-->  `街道 (jiedao98)`
  - `街道 (jiedao98)`  --[west]-->  `街道 (jiedao97)`
  - `街道 (jiedao97)`  --[north]-->  `布店 (budian)`
  - `布店 (budian)`  --[south]-->  `街道 (jiedao97)`
  - `街道 (jiedao97)`  --[west]-->  `街道 (jiedao96)`
  - `街道 (jiedao96)`  --[north]-->  `成衣店 (chengyi)`
  - `成衣店 (chengyi)`  --[south]-->  `街道 (jiedao96)`
  - `街道 (jiedao96)`  --[south]-->  `当铺 (dangpu)`
  - `当铺 (dangpu)`  --[north]-->  `街道 (jiedao96)`
  - `街道 (jiedao96)`  --[west]-->  `街道 (jiedao95)`
  - `街道 (jiedao95)`  --[northwest]-->  `街道 (jiedao85)`
  - `街道 (jiedao85)`  --[north]-->  `街道 (jiedao75)`
  - `街道 (jiedao75)`  --[east]-->  `肉铺 (roupu)`
  - `肉铺 (roupu)`  --[west]-->  `街道 (jiedao75)`
  - `街道 (jiedao75)`  --[north]-->  `街道 (jiedao65)`
  - `街道 (jiedao65)`  --[north]-->  `十字街彩楼 (shizi)`
  - `十字街彩楼 (shizi)`  --[east]-->  `街道 (jiedao56)`
  - `街道 (jiedao56)`  --[east]-->  `街道 (jiedao57)`
  - `街道 (jiedao57)`  --[west]-->  `街道 (jiedao56)`
  - `街道 (jiedao56)`  --[south]-->  `钱庄 (qian)`
  - `钱庄 (qian)`  --[north]-->  `街道 (jiedao56)`
  - `街道 (jiedao56)`  --[west]-->  `十字街彩楼 (shizi)`
  - `十字街彩楼 (shizi)`  --[north]-->  `街道 (jiedao45)`
  - `街道 (jiedao45)`  --[north]-->  `午门 (wumen)`
  - `午门 (wumen)`  --[north]-->  `昭阳宫 (zhaoyang)`
  - `昭阳宫 (zhaoyang)`  --[east]-->  `宫院 (gongyuan)`
  - `宫院 (gongyuan)`  --[east]-->  `华夷阁 (huayi)`
  - `华夷阁 (huayi)`  --[west]-->  `宫院 (gongyuan)`
  - `宫院 (gongyuan)`  --[west]-->  `昭阳宫 (zhaoyang)`
  - `昭阳宫 (zhaoyang)`  --[north]-->  `金銮殿 (jinluan)`
  - `金銮殿 (jinluan)`  --[north]-->  `御花园 (yuhua)`
  - `御花园 (yuhua)`  --[east]-->  `凤亭 (feng)`
  - `凤亭 (feng)`  --[north]-->  `后宫 (hou4)`
  - `后宫 (hou4)`  --[east]-->  `后宫 (hou5)`
  - `后宫 (hou5)`  --[west]-->  `后宫 (hou4)`
  - `后宫 (hou4)`  --[west]-->  `后宫 (hou3)`
  - `后宫 (hou3)`  --[west]-->  `后宫 (hou2)`
  - `后宫 (hou2)`  --[south]-->  `龙阁 (long)`
  - `龙阁 (long)`  --[north]-->  `后宫 (hou2)`
  - `后宫 (hou2)`  --[west]-->  `后宫 (hou1)`
  - `后宫 (hou1)`  --[east]-->  `后宫 (hou2)`
  - `后宫 (hou2)`  --[east]-->  `后宫 (hou3)`
  - `后宫 (hou3)`  --[south]-->  `御花园 (yuhua)`
  - `御花园 (yuhua)`  --[south]-->  `金銮殿 (jinluan)`
  - `金銮殿 (jinluan)`  --[south]-->  `昭阳宫 (zhaoyang)`
  - `昭阳宫 (zhaoyang)`  --[south]-->  `午门 (wumen)`
  - `午门 (wumen)`  --[south]-->  `街道 (jiedao45)`
  - `街道 (jiedao45)`  --[south]-->  `十字街彩楼 (shizi)`
  - `十字街彩楼 (shizi)`  --[west]-->  `街道 (jiedao53)`
  - `街道 (jiedao53)`  --[north]-->  `书局 (shuju)`
  - `书局 (shuju)`  --[south]-->  `街道 (jiedao53)`
  - `街道 (jiedao53)`  --[west]-->  `街道 (jiedao52)`
  - `街道 (jiedao52)`  --[west]-->  `西门 (ximen)`
  - `西门 (ximen)`  --[north]-->  `街道 (jiedao41)`
  - `街道 (jiedao41)`  --[north]-->  `街道 (jiedao31)`
  - `街道 (jiedao31)`  --[east]-->  `药房 (yaofang)`
  - `药房 (yaofang)`  --[west]-->  `街道 (jiedao31)`
  - `街道 (jiedao31)`  --[north]-->  `街道 (jiedao21)`
  - `街道 (jiedao21)`  --[east]-->  `酒馆 (jiuguan)`
  - `酒馆 (jiuguan)`  --[west]-->  `街道 (jiedao21)`
  - `街道 (jiedao21)`  --[west]-->  `客店 (kedian)`
  - `客店 (kedian)`  --[east]-->  `街道 (jiedao21)`
  - `街道 (jiedao21)`  --[south]-->  `街道 (jiedao31)`
  - `街道 (jiedao31)`  --[south]-->  `街道 (jiedao41)`
  - `街道 (jiedao41)`  --[west]-->  `马店 (mafang)`
  - `马店 (mafang)`  --[east]-->  `街道 (jiedao41)`
  - `街道 (jiedao41)`  --[south]-->  `西门 (ximen)`
  - `西门 (ximen)`  --[south]-->  `街道 (jiedao61)`
  - `街道 (jiedao61)`  --[east]-->  `卦签铺 (guaqian)`
  - `卦签铺 (guaqian)`  --[west]-->  `街道 (jiedao61)`
  - `街道 (jiedao61)`  --[south]-->  `街道 (jiedao71)`
  - `街道 (jiedao71)`  --[south]-->  `街道 (jiedao81)`
  - `街道 (jiedao81)`  --[south]-->  `街道 (jiedao91)`
  - `街道 (jiedao91)`  --[east]-->  `街道 (jiedao92)`
  - `街道 (jiedao92)`  --[east]-->  `街道 (jiedao93)`
  - `街道 (jiedao93)`  --[east]-->  `街道 (jiedao94)`
  - `街道 (jiedao94)`  --[southeast]-->  `南门 (nanmen)`
  - `南门 (nanmen)`  --[south]-->  `大路 (dalu3)`
  - `大路 (dalu3)`  --[south]-->  `大路 (dalu4)`
  - `大路 (dalu4)`  --[south]-->  `大路 (dalu5)`
  - `大路 (dalu5)`  --[north]-->  `大路 (dalu4)`
  - `大路 (dalu4)`  --[north]-->  `大路 (dalu3)`
  - `大路 (dalu3)`  --[north]-->  `南门 (nanmen)`
  - `南门 (nanmen)`  --[northwest]-->  `街道 (jiedao94)`
  - `街道 (jiedao94)`  --[west]-->  `街道 (jiedao93)`
  - `街道 (jiedao93)`  --[south]-->  `首饰店 (shoushi)`
  - `首饰店 (shoushi)`  --[north]-->  `街道 (jiedao93)`
  - `街道 (jiedao93)`  --[west]-->  `街道 (jiedao92)`
  - `街道 (jiedao92)`  --[north]-->  `皮店 (pidian)`
  - `皮店 (pidian)`  --[south]-->  `街道 (jiedao92)`
  - `街道 (jiedao92)`  --[west]-->  `街道 (jiedao91)`
  - `街道 (jiedao91)`  --[south]-->  `小吃店 (xiaochi)`
  - `小吃店 (xiaochi)`  --[north]-->  `街道 (jiedao91)`
  - `街道 (jiedao91)`  --[north]-->  `街道 (jiedao81)`
  - `街道 (jiedao81)`  --[west]-->  `水房 (shuifang)`
  - `水房 (shuifang)`  --[east]-->  `街道 (jiedao81)`
  - `街道 (jiedao81)`  --[north]-->  `街道 (jiedao71)`
  - `街道 (jiedao71)`  --[west]-->  `酱房 (jiang)`
  - `酱房 (jiang)`  --[east]-->  `街道 (jiedao71)`
  - `街道 (jiedao71)`  --[north]-->  `街道 (jiedao61)`
  - `街道 (jiedao61)`  --[north]-->  `西门 (ximen)`
  - `西门 (ximen)`  --[west]-->  `大路 (dalu1)`
  - `大路 (dalu1)`  --[east]-->  `西门 (ximen)`
  - `西门 (ximen)`  --[east]-->  `街道 (jiedao52)`
  - `街道 (jiedao52)`  --[east]-->  `街道 (jiedao53)`
  - `街道 (jiedao53)`  --[east]-->  `十字街彩楼 (shizi)`
  - `十字街彩楼 (shizi)`  --[south]-->  `街道 (jiedao65)`
  - `街道 (jiedao65)`  --[west]-->  `瓜果店 (guaguo)`
  - `瓜果店 (guaguo)`  --[east]-->  `街道 (jiedao65)`
  - `街道 (jiedao65)`  --[south]-->  `街道 (jiedao75)`
  - `街道 (jiedao75)`  --[west]-->  `蔬菜市场 (shucai)`
  - `蔬菜市场 (shucai)`  --[east]-->  `街道 (jiedao75)`
  - `街道 (jiedao75)`  --[north]-->  `街道 (jiedao65)`
  - `街道 (jiedao65)`  --[north]-->  `十字街彩楼 (shizi)`
  - `十字街彩楼 (shizi)`  --[east]-->  `街道 (jiedao56)`
  - `街道 (jiedao56)`  --[east]-->  `街道 (jiedao57)`
  - `街道 (jiedao57)`  --[east]-->  `东门 (dongmen)`
  - `东门 (dongmen)`  --[south]-->  `街道 (jiedao68)`
  - `街道 (jiedao68)`  --[west]-->  `帽店 (maodian)`
  - `帽店 (maodian)`  --[east]-->  `街道 (jiedao68)`
  - `街道 (jiedao68)`  --[south]-->  `街道 (jiedao78)`
  - `街道 (jiedao78)`  --[west]-->  `鞋店 (xiedian)`
  - `鞋店 (xiedian)`  --[east]-->  `街道 (jiedao78)`
  - `街道 (jiedao78)`  --[north]-->  `街道 (jiedao68)`
  - `街道 (jiedao68)`  --[north]-->  `东门 (dongmen)`
  - `东门 (dongmen)`  --[north]-->  `街道 (jiedao48)`
  - `街道 (jiedao48)`  --[north]-->  `街道 (jiedao38)`
  - `街道 (jiedao38)`  --[west]-->  `光禄寺 (guanglu)`
  - `光禄寺 (guanglu)`  --[east]-->  `街道 (jiedao38)`
  - `街道 (jiedao38)`  --[north]-->  `街道 (jiedao28)`
  - `街道 (jiedao28)`  --[west]-->  `布道场 (budao)`
  - `布道场 (budao)`  --[east]-->  `街道 (jiedao28)`
  - `街道 (jiedao28)`  --[north]-->  `街道 (jiedao18)`
  - `街道 (jiedao18)`  --[west]-->  `街道 (jiedao17)`
  - `街道 (jiedao17)`  --[west]-->  `街道 (jiedao16)`
  - `街道 (jiedao16)`  --[north]-->  `竹器店 (zhuqi)`
  - `竹器店 (zhuqi)`  --[south]-->  `街道 (jiedao16)`
  - `街道 (jiedao16)`  --[west]-->  `街道 (jiedao15)`
  - `街道 (jiedao15)`  --[west]-->  `街道 (jiedao14)`
  - `街道 (jiedao14)`  --[west]-->  `街道 (jiedao13)`
  - `街道 (jiedao13)`  --[north]-->  `花铺 (huapu)`

### 段落 2
- **起点**: chanfang (禅房)
- **路径**: 孤立节点或已访问。

