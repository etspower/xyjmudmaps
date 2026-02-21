
import os
import re
import json
import collections
import sys
import argparse

# Configuration for manual edges (hidden paths)
# Format: 'folder_name': [('source_node', 'direction', 'target_node'), ...]
MANUAL_EDGES = {
    'baoxiang': [
        ('luochi1', 'down', 'shana'),
        ('luochi2', 'down', 'shanb'),
        ('dongwai', 'southeast', 'dong'),
    ],
    'chechi': [
        # Add manual edges for chechi here if found
        # Example: ('room_a', 'enter', 'room_b')
    ],
    'fengxian': [
        # Add manual edges for fengxian here if found
    ]
}

def parse_lpc_file(filepath):
    """
    Parses a single LPC .c file to extract room info and exits.
    Returns a dict with 'name' and 'exits'.
    """
    # Try decoding with utf-8 first (more common now), then gbk
    content = None
    for encoding in ['utf-8', 'gbk', 'gb18030', 'big5']:
        try:
            with open(filepath, 'r', encoding=encoding) as f:
                content = f.read()
            break
        except UnicodeDecodeError:
            continue
            
    if content is None:
        # Last resort: ignore errors with utf-8
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
        except Exception:
            return None

    # Extract Short Description (Room Name)
    short_match = re.search(r'set\s*\(\s*"short"\s*,\s*"([^"]+)"\s*\)', content)
    short_desc = short_match.group(1) if short_match else "Unknown"

    # Extract Exits
    exits = {}
    exits_block_match = re.search(r'set\s*\(\s*"exits"\s*,\s*\(\[(.*?)\]\)\s*\)', content, re.DOTALL)
    
    if exits_block_match:
        exits_block = exits_block_match.group(1)
        exit_lines = exits_block.split(',')
        for line in exit_lines:
            line = line.strip()
            if not line: continue
            
            match = re.match(r'"([^"]+)"\s*:\s*(.+)', line)
            if match:
                direction = match.group(1)
                raw_path = match.group(2)
                target = raw_path.strip().strip(',').strip(';')
                
                if '__DIR__' in target:
                    target = target.replace('__DIR__', '').strip('"')
                elif target.startswith('"/'):
                    target = target.strip('"') 
                else:
                    target = target.strip('"')

                # Normalize target
                if "/" in target:
                    target = os.path.basename(target)
                
                if target.endswith(".c"):
                    target = target[:-2]
                    
                exits[direction] = target

    return {
        "name": short_desc,
        "exits": exits
    }

def build_graph(map_dir, folder_name):
    nodes = {}
    files = [f for f in os.listdir(map_dir) if f.endswith(".c")]
    
    print(f"Parsing {len(files)} files in {map_dir}...")
    
    for filename in files:
        node_id = filename[:-2]
        filepath = os.path.join(map_dir, filename)
        data = parse_lpc_file(filepath)
        if data:
            nodes[node_id] = data
            
    # Apply manual edges
    if folder_name in MANUAL_EDGES:
        for source, direction, target in MANUAL_EDGES[folder_name]:
            if source in nodes:
                nodes[source]['exits'][direction] = target
                print(f"Added manual edge: {source} -> {direction} -> {target}")

    return nodes

def generate_traversal_path(graph):
    # Heuristic for start node:
    # 1. 'gate', 'enter' in name (common entry points)
    # 2. 'bei1', 'nan1', 'dong1', 'xi1' (common cardinal entries)
    # 3. Alphabetical
    
    candidates = []
    for node_id, data in graph.items():
        score = 0
        if 'gate' in node_id or 'enter' in node_id or 'men' in node_id:
            score += 10
        if 'bei1' in node_id: score += 5
        if 'nan1' in node_id: score += 5
        
        candidates.append((-score, node_id)) # Negative score for ascending sort
            
    candidates.sort() 
    
    start_node = candidates[0][1] if candidates else sorted(graph.keys())[0]
        
    print(f"Selected Start Node: {start_node} ({graph[start_node]['name']})")
    
    visited_nodes = {start_node}
    path_segments = []
    
    current_segment_path = []
    current_segment_start_node = start_node
    current_node = start_node
    
    # Filter broken nodes
    all_nodes = set(graph.keys())
    if 'west' in all_nodes: all_nodes.remove('west')
    
    while len(visited_nodes) < len(all_nodes):
        # Greedy Nearest Neighbor using BFS
        queue = collections.deque([(current_node, [])])
        bfs_visited = {current_node}
        found_target = None
        path_to_target = []
        target_node = None
        
        while queue:
            curr, p = queue.popleft()
            
            # Find closest unvisited node
            if curr not in visited_nodes and curr in all_nodes:
                target_node = curr
                path_to_target = p
                found_target = True
                break
            
            if curr in graph:
                for direction, neighbor in graph[curr]['exits'].items():
                    if neighbor in graph and neighbor not in bfs_visited:
                        bfs_visited.add(neighbor)
                        queue.append((neighbor, p + [direction]))
        
        if found_target:
            current_segment_path.extend(path_to_target)
            current_node = target_node
            visited_nodes.add(current_node)
        else:
            print(f"Cannot reach more unvisited nodes from {current_node}.")
            # End of segment
            # Only append if we actually moved somewhere or if it's the very first node
            # Ideally we want to output something.
            
            path_segments.append({
                "start_node": current_segment_start_node,
                "path": ";".join(current_segment_path),
                "end_node": current_node,
                "end_name": graph[current_node]['name']
            })
            
            # Find new start
            unvisited_list = list(all_nodes - visited_nodes)
            if not unvisited_list:
                current_segment_path = []
                break # All done start_node
                
            unvisited_list.sort() # alphabetical fallback
            next_start = unvisited_list[0]
            print(f"Starting new segment at: {next_start} ({graph[next_start]['name']})")
            
            current_segment_start_node = next_start
            current_node = next_start
            current_segment_path = []
            visited_nodes.add(current_node)
            
    # Add final segment if exists
    if current_segment_path or (current_segment_start_node in visited_nodes and not path_segments):
        path_segments.append({
            "start_node": current_segment_start_node,
            "path": ";".join(current_segment_path),
            "end_node": current_node,
            "end_name": graph[current_node]['name']
        })
            
    stats = f"Visited {len(visited_nodes)}/{len(all_nodes)} nodes."
    print(stats)
    
    return start_node, path_segments, stats

def main():
    parser = argparse.ArgumentParser(description="Generate traversal path for a MUD map directory.")
    parser.add_argument("folder", help="Name of the folder inside original_maps/qujing (e.g., baoxiang)")
    args = parser.parse_args()

    # Determine absolute path to the target folder
    if os.path.isabs(args.folder) and os.path.isdir(args.folder):
        map_dir = args.folder
    else:
        map_dir = os.path.abspath(args.folder)
        if not os.path.isdir(map_dir):
            base_dir = os.path.dirname(os.path.abspath(__file__))
            map_dir = os.path.join(base_dir, args.folder)
    
    if not os.path.exists(map_dir):
        print(f"Error: Directory {map_dir} not found.")
        return

    folder_name = os.path.basename(map_dir)
    print(f"Processing: {folder_name}")

    graph = build_graph(map_dir, folder_name)
    if not graph:
        print("No .c files found or parsed.")
        return

    start_node_id, path_segments, stats = generate_traversal_path(graph)
    
    output_content = ""
    
    for i, segment in enumerate(path_segments):
        seg_start_node = segment['start_node']
        seg_start_name = graph[seg_start_node]['name']
        
        # Format exits for start node
        exits_list = []
        if 'exits' in graph[seg_start_node]:
            for d, t in graph[seg_start_node]['exits'].items():
                exits_list.append(f"{d}: {t}")
        exits_str = ", ".join(exits_list)

        if i == 0:
            output_content += f"起点：{seg_start_name} ({seg_start_node}) (exit: {exits_str})\n"
            output_content += f"路径：{segment['path']}\n"
        else:
            # Info about previous break
            prev_end = path_segments[i-1]['end_node']
            prev_end_name = path_segments[i-1]['end_name']
            
            output_content += f"\n# 中断点：{prev_end_name} ({prev_end})\n"
            output_content += f"# 新起点：{seg_start_name} ({seg_start_node}) (exit: {exits_str})\n"
            output_content += f"路径：{segment['path']}\n"

    output_filename = f"{folder_name}_Path.txt"
    output_file = os.path.join(map_dir, output_filename)
    
    with open(output_file, "w", encoding='utf-8') as f:
        f.write(output_content)
        
    print(f"Path saved to: {output_file}")
    print("-" * 20)
    print(output_content[:300] + "...")

if __name__ == "__main__":
    main()
