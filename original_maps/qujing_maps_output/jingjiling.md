# jingjiling 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    songlin["松林 (songlin)"]
    jingji1["荆棘岭 (jingji1)"]
    jingji4["荆棘岭 (jingji4)"]
    jingji7["荆棘岭 (jingji7)"]
    ping["萝藤坪 (ping)"]
    jingji8["荆棘岭 (jingji8)"]
    jingji2["荆棘岭 (jingji2)"]
    jingji3["荆棘岭 (jingji3)"]
    jingji5["荆棘岭 (jingji5)"]
    huilin["桧林 (huilin)"]
    shiya["石崖 (shiya)"]
    bolin["柏林 (bolin)"]
    xinglin["杏林 (xinglin)"]
    jingji6["荆棘岭 (jingji6)"]
    zhulin["竹林 (zhulin)"]
    bolin --"nw"--> shiya
    bolin --"sw"--> zhulin
    huilin --"e"--> xinglin
    huilin --"ne"--> shiya
    ping --"su"--> shiya
    shiya --"s"--> xinglin
    shiya --"se"--> bolin
    shiya --"sw"--> huilin
    songlin --"ne"--> xinglin
    songlin --"nw"--> huilin
    xinglin --"e"--> bolin
    xinglin --"se"--> zhulin
    xinglin --"sw"--> songlin
    xinglin --"w"--> huilin
    zhulin --"ne"--> bolin
    zhulin --"nw"--> xinglin
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：jingji1 （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: jingji1 (荆棘岭)
- **路径**: 孤立节点或已访问。

### 段落 2
- **起点**: bolin (柏林)
  - `柏林 (bolin)`  --[northwest]-->  `石崖 (shiya)`
  - `石崖 (shiya)`  --[south]-->  `杏林 (xinglin)`
  - `杏林 (xinglin)`  --[southeast]-->  `竹林 (zhulin)`
  - `竹林 (zhulin)`  --[northwest]-->  `杏林 (xinglin)`
  - `杏林 (xinglin)`  --[southwest]-->  `松林 (songlin)`
  - `松林 (songlin)`  --[northwest]-->  `桧林 (huilin)`

### 段落 3
- **起点**: jingji2 (荆棘岭)
- **路径**: 孤立节点或已访问。

### 段落 4
- **起点**: jingji3 (荆棘岭)
- **路径**: 孤立节点或已访问。

### 段落 5
- **起点**: jingji4 (荆棘岭)
- **路径**: 孤立节点或已访问。

### 段落 6
- **起点**: jingji5 (荆棘岭)
- **路径**: 孤立节点或已访问。

### 段落 7
- **起点**: jingji6 (荆棘岭)
- **路径**: 孤立节点或已访问。

### 段落 8
- **起点**: jingji7 (荆棘岭)
- **路径**: 孤立节点或已访问。

### 段落 9
- **起点**: jingji8 (荆棘岭)
- **路径**: 孤立节点或已访问。

### 段落 10
- **起点**: ping (萝藤坪)
- **路径**: 孤立节点或已访问。

