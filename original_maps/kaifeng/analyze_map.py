
import os
import re
import json

MAP_DIR = "/home/xander/xyjmud/original_maps/kaifeng"

def parse_lpc_file(filepath):
    with open(filepath, 'r', encoding='gbk', errors='ignore') as f:
        content = f.read()

    # Extract Short Description
    short_match = re.search(r'set\s*\(\s*"short"\s*,\s*"([^"]+)"\s*\)', content)
    short_desc = short_match.group(1) if short_match else "Unknown"

    # Extract Exits
    exits = {}
    exits_block_match = re.search(r'set\s*\(\s*"exits"\s*,\s*\(\[(.*?)\]\)\s*\)', content, re.DOTALL)
    
    if exits_block_match:
        exits_block = exits_block_match.group(1)
        # Parse individual exits
        # Format: "north" : __DIR__"gate", or "west" : "/d/city/dongmen",
        
        # Regex to find key-value pairs
        # Keys are strings like "north"
        # Values can be __DIR__"filename" or "/absolute/path"
        
        exit_lines = exits_block.split(',')
        for line in exit_lines:
            line = line.strip()
            if not line: continue
            
            # Match "dir" : path
            match = re.match(r'"([^"]+)"\s*:\s*(.+)', line)
            if match:
                direction = match.group(1)
                raw_path = match.group(2)
                
                # Cleanup path
                target = raw_path.strip().strip(',').strip(';')
                
                if target.startswith('__DIR__'):
                    target = target.replace('__DIR__', '').strip('"')
                elif target.startswith('"/'):
                    target = target.strip('"')
                
                # If target is just a filename "gate", append directory if needed, 
                # but for graph building we just want the ID. 
                # If it's absolute path, keep it.
                
                exits[direction] = target

    return {
        "name": short_desc,
        "exits": exits
    }

def main():
    map_data = {}
    
    for filename in os.listdir(MAP_DIR):
        if not filename.endswith(".c"):
            continue
            
        filepath = os.path.join(MAP_DIR, filename)
        node_id = filename.replace(".c", "")
        
        try:
            data = parse_lpc_file(filepath)
            map_data[node_id] = data
        except Exception as e:
            map_data[node_id] = {"error": str(e)}

    print(json.dumps(map_data, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
