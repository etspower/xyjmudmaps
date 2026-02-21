# baihuling 区域地图与路径

## 1. 区域结构图 (完整地图)
```mermaid
graph TD
    jail["囚洞 (jail)"]
    maze_generator["maze (maze_generator)"]
    cave["枯骨洞 (cave)"]
    small_cave["枯骨洞 (small_cave)"]
    small_exit["舍利塔 (small_exit)"]
    entrance["白虎岭 (entrance)"]
```

## 2. 遍历路径 (最短覆盖全节点路径)
该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。
> 起点设定：cave （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）
> **注:** 遇到中断点（如阻碍），路径分为多段。

### 段落 1
- **起点**: cave (枯骨洞)
- **路径**: 孤立节点或已访问。

### 段落 2
- **起点**: entrance (白虎岭)
- **路径**: 孤立节点或已访问。

### 段落 3
- **起点**: jail (囚洞)
- **路径**: 孤立节点或已访问。

### 段落 4
- **起点**: maze_generator (maze)
- **路径**: 孤立节点或已访问。

### 段落 5
- **起点**: small_cave (枯骨洞)
- **路径**: 孤立节点或已访问。

### 段落 6
- **起点**: small_exit (舍利塔)
- **路径**: 孤立节点或已访问。

