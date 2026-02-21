# bibotan 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    shipo1["乱石坡 (shipo1)"]
    hua_li["后花园 (hua_li)"]
    tandi2["潭底小径 (tandi2)"]
    tandi3["潭底小径 (tandi3)"]
    yuetai1["月台小径 (yuetai1)"]
    luhua6["芦花荡 (luhua6)"]
    luhua5["芦花荡 (luhua5)"]
    hanyu["寒玉堂 (hanyu)"]
    yujie["玉阶 (yujie)"]
    furong["芙蓉亭 (furong)"]
    gudu["古渡口 (gudu)"]
    hua_zhen["后花园 (hua_zhen)"]
    shipo2["乱石坡 (shipo2)"]
    hua_kun["后花园 (hua_kun)"]
    lengxiang["冷香殿 (lengxiang)"]
    shuangyu["霜雨轩 (shuangyu)"]
    luhua9["芦花荡 (luhua9)"]
    xiaolu1["潭边小路 (xiaolu1)"]
    shigang1["乱石冈 (shigang1)"]
    luhua1["芦花荡 (luhua1)"]
    shishan["乱石山 (shishan)"]
    yuetai2["月台小径 (yuetai2)"]
    longtai2["龙沙台 (longtai2)"]
    luhua3["芦花荡 (luhua3)"]
    luhua8["芦花荡 (luhua8)"]
    yuemen["月门 (yuemen)"]
    longtai1["龙沙台 (longtai1)"]
    yangchang2["羊肠小路 (yangchang2)"]
    shipo3["乱石坡 (shipo3)"]
    luhua2["芦花荡 (luhua2)"]
    shuijg["碧波潭水晶宫 (shuijg)"]
    yangchang1["羊肠小路 (yangchang1)"]
    luhua4["芦花荡 (luhua4)"]
    hua_dui["后花园 (hua_dui)"]
    hua_kan["后花园 (hua_kan)"]
    xiaolu3["潭边小路 (xiaolu3)"]
    hua_ken["后花园 (hua_ken)"]
    hua_qian["后花园 (hua_qian)"]
    shigang2["乱石冈 (shigang2)"]
    xiaolu4["潭边小路 (xiaolu4)"]
    xiaolu2["潭边小路 (xiaolu2)"]
    sleeproom["睡房 (sleeproom)"]
    yangchang3["羊肠小路 (yangchang3)"]
    luhua7["芦花荡 (luhua7)"]
    shipo4["乱石坡 (shipo4)"]
    hua_gong["后花园 (hua_gong)"]
    tandi1["潭底小径 (tandi1)"]
    jisaiguo/pingxi["平西大路 (jisaiguo/pingxi)"]
    furong --"e"--> hua_li
    furong --"n"--> hua_kun
    furong --"w"--> hua_kan
    gudu --"w"--> xiaolu3
    hua_dui --"sw"--> hua_qian
    hua_dui --"【jump】"--> furong
    hua_gong --"nw"--> hua_kan
    hua_gong --"【jump】"--> furong
    hua_kan --"ne"--> hua_ken
    hua_kan --"【jump】"--> furong
    hua_ken --"ne"--> hua_kun
    hua_ken --"【jump】"--> furong
    hua_kun --"se"--> hua_zhen
    hua_kun --"【jump】"--> furong
    hua_li --"sw"--> hua_dui
    hua_li --"【jump】"--> furong
    hua_qian --"ne"--> hua_dui
    hua_qian --"nw"--> hua_gong
    hua_qian --"【jump】"--> furong
    hua_zhen --"se"--> hua_li
    hua_zhen --"【jump】"--> furong
    jisaiguo/pingxi --"southwest"--> yangchang3
    jisaiguo/pingxi --"sw"--> yangchang3
    longtai1 --"n"--> yujie
    longtai2 --"e"--> sleeproom
    longtai2 --"n"--> yuemen
    luhua1 --"e"--> luhua4
    luhua1 --"n"--> luhua2
    luhua1 --"s"--> luhua3
    luhua2 --"e"--> luhua5
    luhua2 --"n"--> luhua3
    luhua2 --"s"--> luhua1
    luhua3 --"e"--> luhua6
    luhua3 --"n"--> luhua1
    luhua3 --"s"--> luhua2
    luhua4 --"e"--> luhua7
    luhua4 --"n"--> luhua5
    luhua4 --"s"--> luhua6
    luhua5 --"e"--> luhua8
    luhua5 --"n"--> luhua6
    luhua5 --"s"--> luhua4
    luhua6 --"e"--> luhua9
    luhua6 --"n"--> luhua4
    luhua6 --"s"--> luhua5
    luhua7 --"e"--> luhua1
    luhua7 --"n"--> luhua8
    luhua7 --"s"--> luhua9
    luhua8 --"e"--> luhua2
    luhua8 --"n"--> luhua9
    luhua8 --"s"--> luhua7
    luhua9 --"e"--> luhua3
    luhua9 --"n"--> luhua7
    luhua9 --"s"--> luhua8
    shigang1 --"eu"--> shishan
    shigang2 --"ne"--> shipo3
    shipo1 --"nw"--> shipo2
    shipo2 --"nu"--> shigang1
    shipo2 --"s"--> shipo4
    shipo3 --"n"--> yangchang1
    shishan --"nd"--> shigang2
    shuijg --"e"--> hanyu
    shuijg --"n"--> longtai2
    shuijg --"w"--> lengxiang
    tandi1 --"s"--> tandi2
    tandi2 --"s"--> tandi3
    tandi3 --"up"--> gudu
    xiaolu1 --"ne"--> xiaolu2
    xiaolu2 --"e"--> luhua1
    xiaolu3 --"nw"--> xiaolu4
    xiaolu4 --"wu"--> shipo1
    yangchang1 --"nw"--> yangchang2
    yangchang2 --"n"--> yangchang3
    yuemen --"e"--> yuetai1
    yuemen --"n"--> hua_qian
    yuetai1 --"w"--> yuemen
    yuetai2 --"w"--> yuetai1
    yujie --"s"--> longtai1
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：jisaiguo/pingxi （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: jisaiguo/pingxi (平西大路)
  - `平西大路 (jisaiguo/pingxi)`  --[southwest]-->  `羊肠小路 (yangchang3)`

### 段落 2
- **起点**: furong (芙蓉亭)
  - `芙蓉亭 (furong)`  --[east]-->  `后花园 (hua_li)`
  - `后花园 (hua_li)`  --[southwest]-->  `后花园 (hua_dui)`
  - `后花园 (hua_dui)`  --[southwest]-->  `后花园 (hua_qian)`
  - `后花园 (hua_qian)`  --[northwest]-->  `后花园 (hua_gong)`
  - `后花园 (hua_gong)`  --[northwest]-->  `后花园 (hua_kan)`
  - `后花园 (hua_kan)`  --[northeast]-->  `后花园 (hua_ken)`
  - `后花园 (hua_ken)`  --[northeast]-->  `后花园 (hua_kun)`
  - `后花园 (hua_kun)`  --[southeast]-->  `后花园 (hua_zhen)`

### 段落 3
- **起点**: gudu (古渡口)
  - `古渡口 (gudu)`  --[west]-->  `潭边小路 (xiaolu3)`
  - `潭边小路 (xiaolu3)`  --[northwest]-->  `潭边小路 (xiaolu4)`
  - `潭边小路 (xiaolu4)`  --[westup]-->  `乱石坡 (shipo1)`
  - `乱石坡 (shipo1)`  --[northwest]-->  `乱石坡 (shipo2)`
  - `乱石坡 (shipo2)`  --[northup]-->  `乱石冈 (shigang1)`
  - `乱石冈 (shigang1)`  --[eastup]-->  `乱石山 (shishan)`
  - `乱石山 (shishan)`  --[northdown]-->  `乱石冈 (shigang2)`
  - `乱石冈 (shigang2)`  --[northeast]-->  `乱石坡 (shipo3)`
  - `乱石坡 (shipo3)`  --[north]-->  `羊肠小路 (yangchang1)`
  - `羊肠小路 (yangchang1)`  --[northwest]-->  `羊肠小路 (yangchang2)`

### 段落 4
- **起点**: hanyu (寒玉堂)
- **路径**: 孤立节点或已访问。

### 段落 5
- **起点**: lengxiang (冷香殿)
- **路径**: 孤立节点或已访问。

### 段落 6
- **起点**: longtai1 (龙沙台)
  - `龙沙台 (longtai1)`  --[north]-->  `玉阶 (yujie)`

### 段落 7
- **起点**: longtai2 (龙沙台)
  - `龙沙台 (longtai2)`  --[east]-->  `睡房 (sleeproom)`

### 段落 8
- **起点**: luhua1 (芦花荡)
  - `芦花荡 (luhua1)`  --[east]-->  `芦花荡 (luhua4)`
  - `芦花荡 (luhua4)`  --[east]-->  `芦花荡 (luhua7)`
  - `芦花荡 (luhua7)`  --[north]-->  `芦花荡 (luhua8)`
  - `芦花荡 (luhua8)`  --[east]-->  `芦花荡 (luhua2)`
  - `芦花荡 (luhua2)`  --[east]-->  `芦花荡 (luhua5)`
  - `芦花荡 (luhua5)`  --[north]-->  `芦花荡 (luhua6)`
  - `芦花荡 (luhua6)`  --[east]-->  `芦花荡 (luhua9)`
  - `芦花荡 (luhua9)`  --[east]-->  `芦花荡 (luhua3)`

### 段落 9
- **起点**: shipo4 (乱石坡)
- **路径**: 孤立节点或已访问。

### 段落 10
- **起点**: shuangyu (霜雨轩)
- **路径**: 孤立节点或已访问。

### 段落 11
- **起点**: shuijg (碧波潭水晶宫)
  - `碧波潭水晶宫 (shuijg)`  --[north]-->  `龙沙台 (longtai2)`
  - `龙沙台 (longtai2)`  --[north]-->  `月门 (yuemen)`
  - `月门 (yuemen)`  --[east]-->  `月台小径 (yuetai1)`

### 段落 12
- **起点**: tandi1 (潭底小径)
  - `潭底小径 (tandi1)`  --[south]-->  `潭底小径 (tandi2)`
  - `潭底小径 (tandi2)`  --[south]-->  `潭底小径 (tandi3)`

### 段落 13
- **起点**: xiaolu1 (潭边小路)
  - `潭边小路 (xiaolu1)`  --[northeast]-->  `潭边小路 (xiaolu2)`

### 段落 14
- **起点**: yuetai2 (月台小径)
- **路径**: 孤立节点或已访问。

