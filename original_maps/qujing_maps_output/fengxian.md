# fengxian 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    dalu4["大路 (dalu4)"]
    puji["普济寺 (puji)"]
    jiedao2["街道 (jiedao2)"]
    dalu3["大路 (dalu3)"]
    jiedao4["街道 (jiedao4)"]
    shien["施恩堂 (shien)"]
    jiedao8["街道 (jiedao8)"]
    jiedao1["街道 (jiedao1)"]
    jitan["祭坛 (jitan)"]
    guanmao["冠帽店 (guanmao)"]
    jiedao5["街道 (jiedao5)"]
    dalu5["大路 (dalu5)"]
    dalu1["大路 (dalu1)"]
    junhou["郡侯衙 (junhou)"]
    dalu9["大路 (dalu9)"]
    shikou["市口 (shikou)"]
    dalu8["大路 (dalu8)"]
    xiang["香庙 (xiang)"]
    jiedao3["街道 (jiedao3)"]
    jiedao14["街道 (jiedao14)"]
    dalu6["大路 (dalu6)"]
    zhaizhan["斋栈 (zhaizhan)"]
    jiedao7["街道 (jiedao7)"]
    diaoqiao["吊桥 (diaoqiao)"]
    shang["上官府 (shang)"]
    jiedao10["街道 (jiedao10)"]
    dalu2["大路 (dalu2)"]
    shuode["硕德堂 (shuode)"]
    jiedao6["街道 (jiedao6)"]
    jiuguan["酒馆 (jiuguan)"]
    jiedao13["街道 (jiedao13)"]
    daochang["道场 (daochang)"]
    zhaishi["斋室 (zhaishi)"]
    jiedao11["街道 (jiedao11)"]
    ludian["履店 (ludian)"]
    shantang["膳堂 (shantang)"]
    jiedao12["街道 (jiedao12)"]
    dalu7["大路 (dalu7)"]
    jiedao9["街道 (jiedao9)"]
    dalu1 --"sw"--> dalu2
    dalu2 --"ne"--> dalu1
    dalu2 --"sw"--> dalu3
    dalu3 --"ne"--> dalu2
    dalu3 --"s"--> diaoqiao
    dalu4 --"n"--> diaoqiao
    dalu4 --"s"--> dalu5
    dalu5 --"n"--> dalu4
    dalu5 --"s"--> dalu6
    dalu6 --"n"--> dalu5
    dalu6 --"s"--> dalu7
    dalu7 --"n"--> dalu6
    dalu7 --"s"--> dalu8
    dalu8 --"n"--> dalu7
    dalu8 --"sw"--> dalu9
    dalu9 --"ne"--> dalu8
    daochang --"s"--> jiedao1
    diaoqiao --"n"--> dalu3
    diaoqiao --"s"--> dalu4
    diaoqiao --"w"--> jiedao7
    guanmao --"s"--> jiedao5
    jiedao1 --"n"--> daochang
    jiedao1 --"s"--> shikou
    jiedao10 --"n"--> jiedao4
    jiedao10 --"w"--> jiedao9
    jiedao11 --"n"--> shikou
    jiedao11 --"s"--> shang
    jiedao12 --"e"--> jiedao13
    jiedao12 --"n"--> jiedao5
    jiedao13 --"e"--> jiedao14
    jiedao13 --"n"--> jiedao6
    jiedao13 --"w"--> jiedao12
    jiedao14 --"n"--> jiedao7
    jiedao14 --"s"--> xiang
    jiedao14 --"w"--> jiedao13
    jiedao2 --"e"--> jiedao3
    jiedao2 --"n"--> puji
    jiedao2 --"s"--> jiedao8
    jiedao3 --"e"--> jiedao4
    jiedao3 --"n"--> ludian
    jiedao3 --"s"--> jiedao9
    jiedao3 --"w"--> jiedao2
    jiedao4 --"e"--> shikou
    jiedao4 --"n"--> jiuguan
    jiedao4 --"s"--> jiedao10
    jiedao4 --"w"--> jiedao3
    jiedao5 --"e"--> jiedao6
    jiedao5 --"n"--> guanmao
    jiedao5 --"s"--> jiedao12
    jiedao5 --"w"--> shikou
    jiedao6 --"e"--> jiedao7
    jiedao6 --"s"--> jiedao13
    jiedao6 --"w"--> jiedao5
    jiedao7 --"e"--> diaoqiao
    jiedao7 --"n"--> zhaizhan
    jiedao7 --"s"--> jiedao14
    jiedao7 --"w"--> jiedao6
    jiedao8 --"e"--> jiedao9
    jiedao8 --"n"--> jiedao2
    jiedao8 --"w"--> jitan
    jiedao9 --"e"--> jiedao10
    jiedao9 --"n"--> jiedao3
    jiedao9 --"s"--> shantang
    jiedao9 --"w"--> jiedao8
    jitan --"e"--> jiedao8
    jiuguan --"s"--> jiedao4
    junhou --"ne"--> shuode
    junhou --"nw"--> shien
    ludian --"s"--> jiedao3
    puji --"s"--> jiedao2
    shang --"n"--> jiedao11
    shang --"se"--> shuode
    shang --"sw"--> shien
    shantang --"n"--> jiedao9
    shien --"ne"--> shang
    shien --"se"--> junhou
    shikou --"e"--> jiedao5
    shikou --"n"--> jiedao1
    shikou --"s"--> jiedao11
    shikou --"w"--> jiedao4
    shuode --"nw"--> shang
    shuode --"sw"--> junhou
    xiang --"n"--> jiedao14
    zhaishi --"s"--> zhaizhan
    zhaizhan --"n"--> zhaishi
    zhaizhan --"s"--> jiedao7
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：jiedao1 （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: jiedao1 (街道)
  - `街道 (jiedao1)`  --[north]-->  `道场 (daochang)`
  - `道场 (daochang)`  --[south]-->  `街道 (jiedao1)`
  - `街道 (jiedao1)`  --[south]-->  `市口 (shikou)`
  - `市口 (shikou)`  --[east]-->  `街道 (jiedao5)`
  - `街道 (jiedao5)`  --[east]-->  `街道 (jiedao6)`
  - `街道 (jiedao6)`  --[east]-->  `街道 (jiedao7)`
  - `街道 (jiedao7)`  --[east]-->  `吊桥 (diaoqiao)`
  - `吊桥 (diaoqiao)`  --[north]-->  `大路 (dalu3)`
  - `大路 (dalu3)`  --[northeast]-->  `大路 (dalu2)`
  - `大路 (dalu2)`  --[northeast]-->  `大路 (dalu1)`
  - `大路 (dalu1)`  --[southwest]-->  `大路 (dalu2)`
  - `大路 (dalu2)`  --[southwest]-->  `大路 (dalu3)`
  - `大路 (dalu3)`  --[south]-->  `吊桥 (diaoqiao)`
  - `吊桥 (diaoqiao)`  --[south]-->  `大路 (dalu4)`
  - `大路 (dalu4)`  --[south]-->  `大路 (dalu5)`
  - `大路 (dalu5)`  --[south]-->  `大路 (dalu6)`
  - `大路 (dalu6)`  --[south]-->  `大路 (dalu7)`
  - `大路 (dalu7)`  --[south]-->  `大路 (dalu8)`
  - `大路 (dalu8)`  --[southwest]-->  `大路 (dalu9)`
  - `大路 (dalu9)`  --[northeast]-->  `大路 (dalu8)`
  - `大路 (dalu8)`  --[north]-->  `大路 (dalu7)`
  - `大路 (dalu7)`  --[north]-->  `大路 (dalu6)`
  - `大路 (dalu6)`  --[north]-->  `大路 (dalu5)`
  - `大路 (dalu5)`  --[north]-->  `大路 (dalu4)`
  - `大路 (dalu4)`  --[north]-->  `吊桥 (diaoqiao)`
  - `吊桥 (diaoqiao)`  --[west]-->  `街道 (jiedao7)`
  - `街道 (jiedao7)`  --[north]-->  `斋栈 (zhaizhan)`
  - `斋栈 (zhaizhan)`  --[north]-->  `斋室 (zhaishi)`
  - `斋室 (zhaishi)`  --[south]-->  `斋栈 (zhaizhan)`
  - `斋栈 (zhaizhan)`  --[south]-->  `街道 (jiedao7)`
  - `街道 (jiedao7)`  --[south]-->  `街道 (jiedao14)`
  - `街道 (jiedao14)`  --[south]-->  `香庙 (xiang)`
  - `香庙 (xiang)`  --[north]-->  `街道 (jiedao14)`
  - `街道 (jiedao14)`  --[west]-->  `街道 (jiedao13)`
  - `街道 (jiedao13)`  --[west]-->  `街道 (jiedao12)`
  - `街道 (jiedao12)`  --[north]-->  `街道 (jiedao5)`
  - `街道 (jiedao5)`  --[north]-->  `冠帽店 (guanmao)`
  - `冠帽店 (guanmao)`  --[south]-->  `街道 (jiedao5)`
  - `街道 (jiedao5)`  --[west]-->  `市口 (shikou)`
  - `市口 (shikou)`  --[south]-->  `街道 (jiedao11)`
  - `街道 (jiedao11)`  --[south]-->  `上官府 (shang)`
  - `上官府 (shang)`  --[southeast]-->  `硕德堂 (shuode)`
  - `硕德堂 (shuode)`  --[southwest]-->  `郡侯衙 (junhou)`
  - `郡侯衙 (junhou)`  --[northwest]-->  `施恩堂 (shien)`
  - `施恩堂 (shien)`  --[northeast]-->  `上官府 (shang)`
  - `上官府 (shang)`  --[north]-->  `街道 (jiedao11)`
  - `街道 (jiedao11)`  --[north]-->  `市口 (shikou)`
  - `市口 (shikou)`  --[west]-->  `街道 (jiedao4)`
  - `街道 (jiedao4)`  --[north]-->  `酒馆 (jiuguan)`
  - `酒馆 (jiuguan)`  --[south]-->  `街道 (jiedao4)`
  - `街道 (jiedao4)`  --[south]-->  `街道 (jiedao10)`
  - `街道 (jiedao10)`  --[west]-->  `街道 (jiedao9)`
  - `街道 (jiedao9)`  --[north]-->  `街道 (jiedao3)`
  - `街道 (jiedao3)`  --[north]-->  `履店 (ludian)`
  - `履店 (ludian)`  --[south]-->  `街道 (jiedao3)`
  - `街道 (jiedao3)`  --[west]-->  `街道 (jiedao2)`
  - `街道 (jiedao2)`  --[north]-->  `普济寺 (puji)`
  - `普济寺 (puji)`  --[south]-->  `街道 (jiedao2)`
  - `街道 (jiedao2)`  --[south]-->  `街道 (jiedao8)`
  - `街道 (jiedao8)`  --[west]-->  `祭坛 (jitan)`
  - `祭坛 (jitan)`  --[east]-->  `街道 (jiedao8)`
  - `街道 (jiedao8)`  --[east]-->  `街道 (jiedao9)`
  - `街道 (jiedao9)`  --[south]-->  `膳堂 (shantang)`

