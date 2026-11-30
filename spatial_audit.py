import json

with open(r'D:\DPM\extract\decoded_nodes.json', 'r', encoding='utf-8') as f:
    nodes = json.load(f)

node_map = {n['guid']: n for n in nodes}

# Find frames matching Home, About, How we work, Insights hub
frames = {}
for n in nodes:
    name = n.get('name') or ''
    if any(k in name for k in ['Home - Desktop 1440', 'About - Desktop 1440', 'How we work - Desktop 1440', 'Insights hub - Desktop 1440']):
        frames[name] = n
        print('Found frame:', name, 'guid:', n['guid'])

children_map = {}
for n in nodes:
    p = n.get('parent')
    if p:
        children_map.setdefault(p, []).append(n)

def get_descendant_texts(frame_node):
    frame_guid = frame_node['guid']
    results = []
    
    def traverse(curr_node, current_x, current_y):
        t = curr_node.get('transform')
        if t:
            x = current_x + t.get('m02', 0)
            y = current_y + t.get('m12', 0)
        else:
            x = current_x
            y = current_y
        
        text = curr_node.get('text')
        if text and text.strip():
            results.append({
                'text': text.strip(),
                'name': curr_node.get('name'),
                'x': round(x, 2),
                'y': round(y, 2)
            })
        
        for child in children_map.get(curr_node['guid'], []):
            traverse(child, x, y)

    for child in children_map.get(frame_guid, []):
        traverse(child, 0, 0)
    
    # Sort by y, then x
    results.sort(key=lambda item: (item['y'], item['x']))
    return results

print("\n--- SPATIAL EXTRACTION RESULTS (y, then x) ---")
for target_name in ['Home - Desktop 1440', 'About - Desktop 1440', 'How we work - Desktop 1440', 'Insights hub - Desktop 1440']:
    fnode = frames.get(target_name)
    if not fnode:
        print(f"FRAME NOT FOUND: {target_name}")
        continue
    texts = get_descendant_texts(fnode)
    print(f"\nFrame: {target_name} ({len(texts)} texts)")
    for i, item in enumerate(texts[:16]):
        print(f"  {i+1}: (y={item['y']}, x={item['x']}) \"{item['text']}\"")
