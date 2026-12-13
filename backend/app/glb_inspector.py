import json, struct
def inspect_glb(data: bytes, filename: str):
    if len(data) < 20: raise ValueError("Archivo GLB incompleto.")
    magic, version, total = struct.unpack_from("<III", data, 0)
    if magic != 0x46546C67 or version != 2 or total > len(data): raise ValueError("Cabecera GLB 2.0 inválida.")
    offset, doc = 12, None
    while offset + 8 <= total:
        size, kind = struct.unpack_from("<II", data, offset); start = offset + 8
        if start + size > total: raise ValueError("Chunk GLB inválido.")
        if kind == 0x4E4F534A:
            doc = json.loads(data[start:start+size].decode("utf-8").rstrip("\x00 ")); break
        offset = start + size
    if doc is None: raise ValueError("No se encontró el bloque JSON.")
    accessors, meshes = doc.get("accessors", []), doc.get("meshes", [])
    primitives = vertices = triangles = 0
    for mesh in meshes:
        for p in mesh.get("primitives", []):
            primitives += 1; idx = p.get("attributes", {}).get("POSITION")
            count = accessors[idx].get("count", 0) if isinstance(idx, int) and idx < len(accessors) else 0
            vertices += count; ii = p.get("indices")
            elements = accessors[ii].get("count", count) if isinstance(ii, int) and ii < len(accessors) else count
            mode = p.get("mode", 4)
            if mode == 4: triangles += elements // 3
            elif mode in (5, 6): triangles += max(0, elements - 2)
    return {"filename":filename,"file_size_bytes":len(data),"file_size_mb":round(len(data)/1048576,2),"glb_version":version,"mesh_count":len(meshes),"primitive_count":primitives,"vertex_count":vertices,"triangle_count":triangles,"material_count":len(doc.get("materials",[])),"node_count":len(doc.get("nodes",[])),"skin_count":len(doc.get("skins",[])),"animation_count":len(doc.get("animations",[])),"image_count":len(doc.get("images",[])),"scene_count":len(doc.get("scenes",[]))}
