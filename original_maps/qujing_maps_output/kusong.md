# kusong 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    sleep["卧室 (sleep)"]
    wangyue["望月谷 (wangyue)"]
    yongdao8["甬道 (yongdao8)"]
    songlin1["黑松林 (songlin1)"]
    yongdao5["甬道 (yongdao5)"]
    zhongdong["中洞 (zhongdong)"]
    shui["水丙洞 (shui)"]
    jiandi2["涧底小路 (jiandi2)"]
    yongdao6["甬道 (yongdao6)"]
    weapon["兵器盔甲室 (weapon)"]
    yongdao4["前洞 (yongdao4)"]
    huoyun["火云堂 (huoyun)"]
    qingcao0["青草坡 (qingcao0)"]
    yongdao7["甬道 (yongdao7)"]
    guaishiya["怪石崖 (guaishiya)"]
    tu["土戊洞 (tu)"]
    anmen["斜巷 (anmen)"]
    mu["木乙洞 (mu)"]
    songlin3["黑松林 (songlin3)"]
    yongdao2["甬道 (yongdao2)"]
    huo["火丁洞 (huo)"]
    songlin2["黑松林 (songlin2)"]
    yongdao3["甬道 (yongdao3)"]
    xuanjing["玄晶洞 (xuanjing)"]
    baihu["白虎潭 (baihu)"]
    yongdao1["甬道 (yongdao1)"]
    qingcao1["青草坡 (qingcao1)"]
    jin["金甲洞 (jin)"]
    songlin4["黑松林 (songlin4)"]
    kusongjian["枯松涧 (kusongjian)"]
    kitchen["厨房 (kitchen)"]
    jiandi["涧底 (jiandi)"]
    xingfang["刑房 (xingfang)"]
    baihu --"【swim】"--> xuanjing
    guaishiya --"n"--> yongdao1
    huoyun --"e"--> tu
    huoyun --"n"--> shui
    huoyun --"ne"--> huo
    huoyun --"nw"--> mu
    huoyun --"w"--> jin
    jiandi2 --"ne"--> wangyue
    jiandi2 --"sw"--> qingcao0
    kusongjian --"n"--> guaishiya
    qingcao0 --"w"--> qingcao1
    qingcao1 --"e"--> qingcao1
    qingcao1 --"s"--> qingcao1
    qingcao1 --"w"--> qingcao1
    songlin1 --"ne"--> songlin3
    songlin1 --"nw"--> songlin2
    songlin1 --"se"--> songlin2
    songlin1 --"sw"--> songlin3
    songlin2 --"nw"--> songlin1
    songlin2 --"se"--> songlin1
    songlin2 --"sw"--> songlin4
    songlin3 --"nw"--> songlin4
    songlin3 --"se"--> songlin4
    songlin3 --"sw"--> songlin1
    songlin4 --"ne"--> songlin2
    songlin4 --"nw"--> songlin3
    songlin4 --"se"--> songlin3
    songlin4 --"sw"--> songlin2
    wangyue --"n"--> baihu
    xuanjing --"【swim】"--> baihu
    yongdao1 --"ne"--> yongdao2
    yongdao1 --"nw"--> yongdao3
    yongdao2 --"sw"--> yongdao1
    yongdao3 --"se"--> yongdao1
    yongdao3 --"w"--> yongdao5
    yongdao4 --"se"--> yongdao2
    yongdao4 --"sw"--> yongdao3
    yongdao5 --"w"--> anmen
    yongdao6 --"s"--> yongdao4
    yongdao7 --"s"--> zhongdong
    yongdao8 --"e"--> xingfang
    yongdao8 --"s"--> weapon
    yongdao8 --"w"--> zhongdong
    zhongdong --"e"--> yongdao8
    zhongdong --"s"--> yongdao6
    zhongdong --"w"--> sleep
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：anmen （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: anmen (斜巷)
- **路径**: 孤立节点或已访问。

### 段落 2
- **起点**: baihu (白虎潭)
  - `白虎潭 (baihu)`  --[【swim】]-->  `玄晶洞 (xuanjing)`

### 段落 3
- **起点**: guaishiya (怪石崖)
  - `怪石崖 (guaishiya)`  --[north]-->  `甬道 (yongdao1)`
  - `甬道 (yongdao1)`  --[northeast]-->  `甬道 (yongdao2)`
  - `甬道 (yongdao2)`  --[southwest]-->  `甬道 (yongdao1)`
  - `甬道 (yongdao1)`  --[northwest]-->  `甬道 (yongdao3)`
  - `甬道 (yongdao3)`  --[west]-->  `甬道 (yongdao5)`

### 段落 4
- **起点**: huo (火丁洞)
- **路径**: 孤立节点或已访问。

### 段落 5
- **起点**: huoyun (火云堂)
  - `火云堂 (huoyun)`  --[east]-->  `土戊洞 (tu)`

### 段落 6
- **起点**: jiandi (涧底)
- **路径**: 孤立节点或已访问。

### 段落 7
- **起点**: jiandi2 (涧底小路)
  - `涧底小路 (jiandi2)`  --[northeast]-->  `望月谷 (wangyue)`

### 段落 8
- **起点**: jin (金甲洞)
- **路径**: 孤立节点或已访问。

### 段落 9
- **起点**: kitchen (厨房)
- **路径**: 孤立节点或已访问。

### 段落 10
- **起点**: kusongjian (枯松涧)
- **路径**: 孤立节点或已访问。

### 段落 11
- **起点**: mu (木乙洞)
- **路径**: 孤立节点或已访问。

### 段落 12
- **起点**: qingcao0 (青草坡)
  - `青草坡 (qingcao0)`  --[west]-->  `青草坡 (qingcao1)`

### 段落 13
- **起点**: shui (水丙洞)
- **路径**: 孤立节点或已访问。

### 段落 14
- **起点**: sleep (卧室)
- **路径**: 孤立节点或已访问。

### 段落 15
- **起点**: songlin1 (黑松林)
  - `黑松林 (songlin1)`  --[northeast]-->  `黑松林 (songlin3)`
  - `黑松林 (songlin3)`  --[northwest]-->  `黑松林 (songlin4)`
  - `黑松林 (songlin4)`  --[northeast]-->  `黑松林 (songlin2)`

### 段落 16
- **起点**: weapon (兵器盔甲室)
- **路径**: 孤立节点或已访问。

### 段落 17
- **起点**: xingfang (刑房)
- **路径**: 孤立节点或已访问。

### 段落 18
- **起点**: yongdao4 (前洞)
- **路径**: 孤立节点或已访问。

### 段落 19
- **起点**: yongdao6 (甬道)
- **路径**: 孤立节点或已访问。

### 段落 20
- **起点**: yongdao7 (甬道)
  - `甬道 (yongdao7)`  --[south]-->  `中洞 (zhongdong)`
  - `中洞 (zhongdong)`  --[east]-->  `甬道 (yongdao8)`

