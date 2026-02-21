
import os
import re
import json
import collections

MAP_DIR = "/home/xander/xyjmud/original_maps/qujing/baoxiang"
OUTPUT_FILE = os.path.join(MAP_DIR, "baoxiang_Path.txt")

def parse_lpc_file(filepath):
    """
    Parses a single LPC .c file to extract room info and exits.
    Returns a dict with 'name' and 'exits'.
    """
    try:
        with open(filepath, 'r', encoding='gbk', errors='ignore') as f:
            content = f.read()
    except Exception as e:
        print(f"Error reading {filepath}: {e}")
        return None

    # Extract Short Description (Room Name)
    short_match = re.search(r'set\s*\(\s*"short"\s*,\s*"([^"]+)"\s*\)', content)
    short_desc = short_match.group(1) if short_match else "Unknown"

    # Extract Exits
    exits = {}
    # Use re.DOTALL to match across newlines
    exits_block_match = re.search(r'set\s*\(\s*"exits"\s*,\s*\(\[(.*?)\]\)\s*\)', content, re.DOTALL)
    
    if exits_block_match:
        exits_block = exits_block_match.group(1)
        # Parse individual exits
        # Format can vary: "north" : __DIR__"gate", or "west" : "/d/city/dongmen", etc.
        
        exit_lines = exits_block.split(',')
        for line in exit_lines:
            line = line.strip()
            if not line: continue
            
            # Match "dir" : path
            # We want to capture the direction and the target path
            match = re.match(r'"([^"]+)"\s*:\s*(.+)', line)
            if match:
                direction = match.group(1)
                raw_path = match.group(2)
                
                # Cleanup path
                target = raw_path.strip().strip(',').strip(';')
                
                # Handle __DIR__
                if '__DIR__' in target:
                    target = target.replace('__DIR__', '').strip('"')
                    # If it's just a filename "gate", it implies __DIR__"gate" -> /path/to/current/gate
                    # We will store just the basename for local links, or full path for others
                elif target.startswith('"/'):
                     # Absolute path
                    target = target.strip('"') 
                else:
                    # Might be just a string like "gate" if the macro expansion was weird, 
                    # but usually it's __DIR__"gate" or "/path/to/gate"
                    target = target.strip('"')

                # Normalize target to be just the filename (node ID) if it's in the same directory
                # or keep it as is if it's external.
                # For this specific task, we only care about nodes inside the Baoxiang directory.
                
                # Check if it looks like an absolute path to another area
                if "/" in target:
                    # Check if it points to THIS directory
                    if target.startswith("/d/qujing/baoxiang/"):
                        target = os.path.basename(target)
                    elif target.startswith(MAP_DIR): # unlikely but possible
                        target = os.path.basename(target)
                    else:
                        # External link, ignore for traversal *of this area*
                        # or mark as external? For now, we only want to traverse THIS area.
                        continue
                
                # Remove .c extension if present
                if target.endswith(".c"):
                    target = target[:-2]
                    
                exits[direction] = target

    return {
        "name": short_desc,
        "exits": exits
    }

def build_graph():
    """
    Scans the directory and builds a graph of the map.
    Returns:
        nodes: dict {node_id: {name, exits}}
        reverse_exits: dict {target_node: [(source_node, direction), ...]}
    """
    nodes = {}
    
    files = [f for f in os.listdir(MAP_DIR) if f.endswith(".c")]
    
    print(f"Parsing {len(files)} files in {MAP_DIR}...")
    
    for filename in files:
        node_id = filename[:-2] # remove .c
        filepath = os.path.join(MAP_DIR, filename)
        data = parse_lpc_file(filepath)
        if data:
            nodes[node_id] = data
            
    # Manually add edges for hidden paths
    # luochi1 -> down -> shana
    if 'luochi1' in nodes and 'shana' in nodes:
        nodes['luochi1']['exits']['down'] = 'shana'
        print("Added manual edge: luochi1 -> down -> shana")
        
    # luochi2 -> down -> shanb
    if 'luochi2' in nodes and 'shanb' in nodes:
        nodes['luochi2']['exits']['down'] = 'shanb'
        print("Added manual edge: luochi2 -> down -> shanb")

    # dongwai -> southeast -> dong (requires break shi ban)
    # We will assume the user can break it or just wants the path to traverse it.
    if 'dongwai' in nodes and 'dong' in nodes:
        nodes['dongwai']['exits']['southeast'] = 'dong'
        print("Added manual edge: dongwai -> southeast -> dong")

    return nodes

def bfs_path(start_node, end_node, graph):
    """
    Finds shortest path from start_node to end_node using BFS.
    Returns a list of directions: ['n', 'e', 's']
    """
    queue = collections.deque([(start_node, [])])
    visited = {start_node}
    
    while queue:
        current, path = queue.popleft()
        
        if current == end_node:
            return path
        
        # Check exits
        if current in graph:
            for direction, target in graph[current]['exits'].items():
                # Only traverse to nodes that exist in our graph (local area)
                if target in graph and target not in visited:
                    visited.add(target)
                    new_path = path + [direction]
                    queue.append((target, new_path))
                    
    return None

def generate_traversal_path(graph):
    """
    Generates a path that visits all reachable nodes in the graph.
    Heuristic: Greedy Nearest Neighbor.
    """
    # 1. Choose a start node. 'bei1' seems like a good entrance (North Gate).
    # If 'bei1' doesn't exist, pick the first one sorted alphabetically.
    start_node = 'bei1'
    if start_node not in graph:
        # Try finding a node that has 'bei' in it, or just random
        candidates = [n for n in graph.keys() if 'bei' in n]
        if candidates:
            start_node = candidates[0]
        else:
            start_node = sorted(graph.keys())[0]
        
    print(f"Starting at: {start_node}")
    
    visited_nodes = {start_node}
    path_directions = []
    
    current_node = start_node
    
    # Set of all nodes we want to visit
    # Filter out nodes that are known to be completely isolated or broken like 'west'
    all_nodes = set(graph.keys())
    if 'west' in all_nodes:
        all_nodes.remove('west') # Known broken
    
    # Loop until we visited everything or get stuck
    while len(visited_nodes) < len(all_nodes):
        # Find nearest unvisited node using BFS
        # Use a BFS from current_node to find the CLOSEST unvisited node
        
        queue = collections.deque([(current_node, [])])
        bfs_visited = {current_node}
        found_target = None
        path_to_target = []
        target_node = None
        
        while queue:
            curr, p = queue.popleft()
            
            # If we found an unvisited node, bingo!
            if curr not in visited_nodes and curr in all_nodes:
                target_node = curr
                path_to_target = p
                found_target = True
                break
            
            # Expand neighbors
            if curr in graph:
                for direction, neighbor in graph[curr]['exits'].items():
                    if neighbor in graph and neighbor not in bfs_visited:
                        bfs_visited.add(neighbor)
                        queue.append((neighbor, p + [direction]))
        
        if found_target:
            # We found a path to an unvisited node
            # Execute the path
            path_directions.extend(path_to_target)
            current_node = target_node
            visited_nodes.add(current_node)
            # print(f"Visited {current_node} ({len(visited_nodes)}/{len(all_nodes)})")
        else:
            # We cannot reach any more unvisited nodes from here.
            # This implies the graph has disconnected components or one-way traps.
            print("Cannot reach any more unvisited nodes.")
            unvisited = all_nodes - visited_nodes
            print(f"Unvisited nodes: {unvisited}")
            break
            
    print(f"Path generated. Length: {len(path_directions)} steps.")
    print(f"Visited {len(visited_nodes)} out of {len(all_nodes)} nodes (excluding 'west').")
    
    return ";".join(path_directions)

def main():
    graph = build_graph()
    full_path = generate_traversal_path(graph)
    
    print(f"Saving path to {OUTPUT_FILE}...")
    with open(OUTPUT_FILE, "w", encoding='utf-8') as f:
        f.write(full_path)
    
    print("Done! Here is the first 100 chars of the path:")
    print(full_path[:100] + "...")

if __name__ == "__main__":
    main()
