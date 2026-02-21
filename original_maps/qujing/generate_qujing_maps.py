#!/usr/bin/env python3
import os
import re
import argparse

MAP_DIR = "/home/xander/xyjmud/original_maps/qujing"
FLY_FILE = "/home/xander/xyjmud/original_maps/fly.c"
OUTPUT_DIR = "/home/xander/xyjmud/original_maps/qujing_maps_output"

# 外部依赖注入：当处理某个文件夹时，如果需要其他文件夹的节点作为其地图的一部分（如起点或特殊通道），在这里定义。
# 格式: '目标文件夹': ['依赖的相对路径1', ...]
EXTERNAL_DEPENDENCIES = {
    'bibotan': ['jisaiguo/pingxi'],
    'baotou': ['nuerguo/greenyard']
}

MANUAL_STARTS = {
    'bibotan': 'jisaiguo/pingxi', # 改为从pingxi开始
    'baotou': 'nuerguo/greenyard',
    'baihuling': 'shanjiao',
    'yingchou': 'jian'
}

INTERRUPT_NODES = ['longfeng']

MAZE_NODES = set([
    'wzgmaze1', 'wzgmaze2', 'wzgmaze3', 'wzgmaze4', 'wzgmaze5', 'wzgmaze6', 'wzgmaze7', 'wzgmaze8',
    'bhdmaze1', 'bhdmaze2', 'bhdmaze3', 'bhdmaze4' 
])

MANUAL_EDGES = {
    'wudidong': [
        ('temple-houdian', '【push】', 'chufang'),
    ],
    'bibotan': [
        ('gudu', '【dive】', 'gongmen'),
        ('jisaiguo/pingxi', 'southwest', 'yangchang3') # jisaiguo/pingxi -> yangchang3
    ],
    'baotou': [
        ('nuerguo/greenyard', '【enter】', 'dongwai') # Example condition
    ]
}

DIR_MAP = {
    "east": "e", "south": "s", "west": "w", "north": "n",
    "southeast": "se", "southwest": "sw", "northeast": "ne", "northwest": "nw",
    "up": "up", "down": "down", "enter": "enter", "out": "out",
    "eastup": "eu", "southup": "su", "westup": "wu", "northup": "nu",
    "eastdown": "ed", "southdown": "sd", "westdown": "wd", "northdown": "nd"
}

def clean_target(target):
    if "__DIR__" in target:
        target = target.replace("__DIR__", "").strip('"')
    target = target.strip().strip('"').strip(';').strip(',')
    if "/" in target:
        target = os.path.basename(target)
    if target.endswith(".c"):
        target = target[:-2]
    return target

def parse_fly_starts():
    starts = {}
    if not os.path.exists(FLY_FILE):
        return starts
    
    with open(FLY_FILE, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    match = re.search(r'if\(arg=="stone"\)(.*)loc\s*=\s*"/d/qujing/lingshan/dalu1.c";', content, re.DOTALL)
    if not match:
        match = re.search(r'if\(arg=="stone"\)(.*)', content, re.DOTALL)
    
    if match:
        lines = match.group(1).split('\n')
        current_arg = ""
        for line in lines:
            arg_m = re.search(r'else if\(arg=="([^"]+)"\)', line)
            if arg_m:
                current_arg = arg_m.group(1)
            
            loc_m = re.search(r'loc\s*=\s*"/d/qujing/([^/]+)/([^.]+)\.c"', line)
            if loc_m:
                folder = loc_m.group(1)
                file_name = loc_m.group(2)
                starts[folder] = file_name
    
    for k, v in MANUAL_STARTS.items():
        starts[k] = v
        
    return starts

def parse_lpc_file(filepath):
    content = ""
    for enc in ['utf-8', 'gbk', 'gb18030', 'big5']:
        try:
            with open(filepath, 'r', encoding=enc) as f:
                content = f.read()
            break
        except UnicodeDecodeError:
            pass

    if not content:
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
        except Exception:
            return None

    short_match = re.search(r'set\s*\(\s*"short"\s*,\s*"([^"]+)"\s*\)', content)
    short_desc = short_match.group(1) if short_match else "Unknown"

    exits = {}
    exits_block_match = re.search(r'set\s*\(\s*"exits"\s*,\s*\(\[(.*?)\]\)\s*\)', content, re.DOTALL)
    if exits_block_match:
        exits_block = exits_block_match.group(1)
        for line in exits_block.split(','):
            line = line.strip()
            if not line or line.startswith("//"): continue
            m = re.match(r'"([^"]+)"\s*:\s*(.+)', line)
            if m:
                direction = m.group(1)
                target = clean_target(m.group(2))
                exits[direction] = target

    special_exits = {}
    verbs = re.findall(r'add_action\s*\(\s*"[^"]+"\s*,\s*"([^"]+)"\s*\)', content)
    moves = re.findall(r'move\s*\(\s*"([^"]+)"\s*\)', content)
    
    for mtarget in moves:
        if "qujing" in mtarget:
            t = clean_target(mtarget)
            verb = verbs[0] if verbs else "act"
            if t not in exits.values():
                special_exits[f"【{verb}】"] = t

    return {
        "name": short_desc,
        "exits": exits,
        "special_exits": special_exits
    }

def get_coverage_path(graph, start_node):
    all_nodes = set(graph.keys())
    target_nodes = {n for n in all_nodes if not any(maze in n for maze in MAZE_NODES)}
    
    if not target_nodes:
        return []

    visited = set()
    segments = []
    
    if start_node not in target_nodes:
        if target_nodes:
            start_node = sorted(list(target_nodes))[0]
        else:
            return []
        
    current_start = start_node
    
    while target_nodes - visited:
        if current_start not in target_nodes - visited:
            current_start = sorted(list(target_nodes - visited))[0]
            
        segment_path = []
        curr = current_start
        visited.add(curr)
        
        while True:
            unvisited = target_nodes - visited
            if not unvisited:
                break
                
            neighbors = []
            for d, t in graph[curr]['exits'].items():
                if t in target_nodes: neighbors.append((d, t))
            for d, t in graph[curr]['special_exits'].items():
                if t in target_nodes: neighbors.append((d, t))
                
            unvisited_neighbors = [(d, t) for d, t in neighbors if t in unvisited]
            
            if unvisited_neighbors:
                d, nxt = sorted(unvisited_neighbors)[0]
                segment_path.append((curr, d, nxt))
                curr = nxt
                visited.add(curr)
                if any(intr in curr for intr in INTERRUPT_NODES):
                    break
            else:
                queue = [(curr, [])]
                bfs_visited = {curr}
                found = False
                
                while queue:
                    q_curr, q_path = queue.pop(0)
                    
                    q_neighbors = []
                    for d, t in graph[q_curr]['exits'].items():
                        if t in target_nodes: q_neighbors.append((d, t))
                    for d, t in graph[q_curr]['special_exits'].items():
                        if t in target_nodes: q_neighbors.append((d, t))
                        
                    has_unvisited = any(t in unvisited for d, t in q_neighbors)
                    if has_unvisited and not any(intr in q_curr for intr in INTERRUPT_NODES):
                        segment_path.extend(q_path)
                        curr = q_curr
                        found = True
                        break
                        
                    for d, t in q_neighbors:
                        if t not in bfs_visited:
                            bfs_visited.add(t)
                            queue.append((t, q_path + [(q_curr, d, t)]))
                            
                if not found:
                    break

        segments.append({
            'start': current_start,
            'path': segment_path
        })

    return segments

def generate_mermaid_graph(graph):
    lines = ["graph TD"]
    
    for node, data in graph.items():
        safename = data['name'].replace('"', "'")
        lines.append(f"    {node}[\"{safename} ({node})\"]")
            
    edges = []
    for node, data in graph.items():
        for d, t in data['exits'].items():
            if t in graph:
                short_d = DIR_MAP.get(d, d)
                edges.append(f"    {node} --\"{short_d}\"--> {t}")
        for d, t in data['special_exits'].items():
            if t in graph:
                edges.append(f"    {node} --\"{d}\"--> {t}")
                
    for e in sorted(list(set(edges))):
        lines.append(e)
            
    return "\n".join(lines)

def process_folder(folder, starts_dict):
    full_path = os.path.join(MAP_DIR, folder)
    if not os.path.isdir(full_path):
        print(f"Error: Directory {full_path} not found.")
        return
        
    print(f"=====================================")
    print(f"Processing folder: {folder}")
    if folder in EXTERNAL_DEPENDENCIES:
        print(f"[*] Notice: {folder} has external dependencies: {EXTERNAL_DEPENDENCIES[folder]}")
    
    files = [f for f in os.listdir(full_path) if f.endswith(".c")]
    if not files:
        print(f"Error: No .c files found in {full_path}.")
        return
    
    graph = {}
    for f in files:
        node_id = f[:-2]
        file_path = os.path.join(full_path, f)
        data = parse_lpc_file(file_path)
        if data:
            graph[node_id] = data
            
    # Load external dependencies if any
    if folder in EXTERNAL_DEPENDENCIES:
        for ext_rel_path in EXTERNAL_DEPENDENCIES[folder]:
            ext_file_path = os.path.join(MAP_DIR, ext_rel_path + ".c")
            if os.path.exists(ext_file_path):
                ext_data = parse_lpc_file(ext_file_path)
                if ext_data:
                    graph[ext_rel_path] = ext_data
                    print(f"Loaded external dependency node: {ext_rel_path}")
            else:
                print(f"Warning: External dependency {ext_file_path} not found.")

    if folder in MANUAL_EDGES:
        for src, d, tgt in MANUAL_EDGES[folder]:
            if src in graph:
                graph[src]['special_exits'][d] = tgt
                
    start_point = starts_dict.get(folder, sorted(list(graph.keys()))[0])
    if start_point not in graph:
        start_point = sorted(list(graph.keys()))[0]
        
    segments = get_coverage_path(graph, start_node=start_point)
    mermaid = generate_mermaid_graph(graph)
    
    md = f"# {folder} 区域地图与路径\n\n"
    
    md += f"## 1. 区域结构图 (完整地图)\n"
    md += f"```mermaid\n{mermaid}\n```\n\n"
    
    md += f"## 2. 遍历路径 (最短覆盖全节点路径)\n"
    md += f"该路径涵盖了迷宫(`wzgmaze`等)外所有的房间节点。\n"
    md += f"> 起点设定：{start_point} （若fly.c中有对应随机点，则提取它的基础名称。极其特殊地点如bibotan从相邻图引入起点）\n"
    md += f"> **注:** 遇到中断点（如阻碍），路径分为多段。\n\n"
    
    for i, seg in enumerate(segments):
        start_id = seg['start']
        sname = graph[start_id]['name'] if start_id in graph else 'Unknown'
        md += f"### 段落 {i+1}\n"
        md += f"- **起点**: {start_id} ({sname})\n"
        if not seg['path']:
            md += "- **路径**: 孤立节点或已访问。\n"
        for step in seg['path']:
            src, d, tgt = step
            src_name = graph[src]['name'] if src in graph else 'Unknown'
            tgt_name = graph[tgt]['name'] if tgt in graph else 'Unknown'
            md += f"  - `{src_name} ({src})`  --[{d}]-->  `{tgt_name} ({tgt})`\n"
        md += "\n"
        
    out_file = os.path.join(OUTPUT_DIR, f"{folder}.md")
    with open(out_file, "w", encoding='utf-8') as f:
        f.write(md)
        
    print(f"Successfully generated {out_file}")

def main():
    parser = argparse.ArgumentParser(description="Generate map and path for a specific qujing directory.")
    parser.add_argument("folder", help="The name of the folder inside qujing (e.g., baoxiang). Use 'ALL' to process all sequentially.")
    args = parser.parse_args()

    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        
    starts = parse_fly_starts()
    
    excludes = ['DOC', 'qujingren', 'start']
    
    if args.folder == "ALL":
        for item in sorted(os.listdir(MAP_DIR)):
            if item in excludes: continue
            if os.path.isdir(os.path.join(MAP_DIR, item)):
                process_folder(item, starts)
    else:
        process_folder(args.folder, starts)
            
if __name__ == "__main__":
    main()
