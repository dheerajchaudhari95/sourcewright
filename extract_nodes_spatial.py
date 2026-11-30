import zipfile, struct, zlib, json

with zipfile.ZipFile(r'D:\DPM\SourceWright.fig', 'r') as z:
    b = z.read('canvas.fig')

schema_len = struct.unpack('<I', b[12:16])[0]
raw_schema = zlib.decompress(b[16:16+schema_len], -zlib.MAX_WBITS)

class ByteBuffer:
    def __init__(self, data):
        self.data = data
        self.pos = 0

    def read_byte(self):
        b = self.data[self.pos]
        self.pos += 1
        return b

    def read_varuint(self):
        res = 0
        shift = 0
        while True:
            b = self.read_byte()
            res |= (b & 0x7F) << shift
            if not (b & 0x80):
                break
            shift += 7
        return res

    def read_varint(self):
        v = self.read_varuint()
        return (v >> 1) ^ (-(v & 1))

    def read_varfloat(self):
        first = self.read_byte()
        if first == 0:
            return 0.0
        b1 = self.read_byte()
        b2 = self.read_byte()
        b3 = self.read_byte()
        bits = first | (b1 << 8) | (b2 << 16) | (b3 << 24)
        bits = ((bits << 23) & 0xFFFFFFFF) | (bits >> 9)
        return struct.unpack('<f', struct.pack('<I', bits))[0]

    def read_string(self):
        end = self.data.find(b'\x00', self.pos)
        s = self.data[self.pos:end].decode('utf-8', errors='replace')
        self.pos = end + 1
        return s

bb = ByteBuffer(raw_schema)
num_defs = bb.read_varuint()
defs = []
kinds = ['ENUM', 'STRUCT', 'MESSAGE']

for i in range(num_defs):
    dname = bb.read_string()
    kind = kinds[bb.read_byte()]
    nfields = bb.read_varuint()
    fields = {}
    for j in range(nfields):
        fname = bb.read_string()
        ftype = bb.read_varint()
        isArray = bool(bb.read_byte() & 1)
        val = bb.read_varuint()
        fields[val] = (fname, ftype, isArray)
    defs.append({'name': dname, 'kind': kind, 'fields': fields, 'index': i})

def_by_name = {d['name']: d for d in defs}

def decode_val(buf, type_idx):
    if type_idx == -1: return buf.read_byte() != 0
    if type_idx == -2: return buf.read_byte()
    if type_idx == -3: return buf.read_varint()
    if type_idx == -4: return buf.read_varuint()
    if type_idx == -5: return buf.read_varfloat()
    if type_idx == -6: return buf.read_string()
    if type_idx == -7:
        cnt = buf.read_varuint()
        blob = buf.data[buf.pos:buf.pos+cnt]
        buf.pos += cnt
        return blob
    d = defs[type_idx]
    if d['kind'] == 'ENUM':
        return buf.read_varuint()
    if d['kind'] == 'STRUCT':
        res = {}
        for val in sorted(d['fields'].keys()):
            fname, ftype, isArray = d['fields'][val]
            if isArray:
                cnt = buf.read_varuint()
                res[fname] = [decode_val(buf, ftype) for _ in range(cnt)]
            else:
                res[fname] = decode_val(buf, ftype)
        return res
    if d['kind'] == 'MESSAGE':
        res = {}
        while True:
            val = buf.read_varuint()
            if val == 0:
                break
            if val in d['fields']:
                fname, ftype, isArray = d['fields'][val]
                if isArray:
                    cnt = buf.read_varuint()
                    res[fname] = [decode_val(buf, ftype) for _ in range(cnt)]
                else:
                    res[fname] = decode_val(buf, ftype)
            else:
                # If unknown field, we cannot safely skip without length prefix unless we inspect
                raise ValueError(f"Unknown field {val} in message {d['name']}")
        return res

with open(r'D:\DPM\extract\canvas_raw.bin', 'rb') as f:
    canvas_bytes = f.read()

dbb = ByteBuffer(canvas_bytes)
msg_def = def_by_name['Message']

print("Decoding top-level Message...")
top_message = {}
while True:
    tag = dbb.read_varuint()
    if tag == 0:
        break
    finfo = msg_def['fields'].get(tag)
    if not finfo:
        print(f"Unknown top-level tag {tag}")
        break
    fname, ftype, isArray = finfo
    print(f"Reading field {fname}...")
    if isArray:
        cnt = dbb.read_varuint()
        top_message[fname] = [decode_val(dbb, ftype) for _ in range(cnt)]
    else:
        top_message[fname] = decode_val(dbb, ftype)

print("Top-level message decoded successfully!")
node_changes = top_message.get('nodeChanges', [])
print(f"Total nodeChanges: {len(node_changes)}")

# Let's save decoded node_changes summary or inspect nodes
nodes_by_guid = {}
for nc in node_changes:
    guid = nc.get('guid')
    if guid:
        # GUID is struct with sessionID, localID
        gid = f"{guid.get('sessionID')}:{guid.get('localID')}"
        nodes_by_guid[gid] = nc

print(f"Indexed {len(nodes_by_guid)} nodes by GUID.")

# Let's write out spatial extraction logic
with open(r'D:\DPM\extract\decoded_nodes.json', 'w', encoding='utf-8') as out:
    # Save a lightweight version
    lw = []
    for gid, nc in nodes_by_guid.items():
        pguid = nc.get('parentIndex', {}).get('guid') if nc.get('parentIndex') else None
        pgid = f"{pguid.get('sessionID')}:{pguid.get('localID')}" if pguid else None
        text = nc.get('textData', {}).get('characters') if nc.get('textData') else None
        lw.append({
            'guid': gid,
            'parent': pgid,
            'name': nc.get('name'),
            'type': nc.get('type'),
            'transform': nc.get('transform'),
            'size': nc.get('size'),
            'text': text
        })
    json.dump(lw, out, indent=2)

print("Wrote lightweight decoded nodes to D:\\DPM\\extract\\decoded_nodes.json")
