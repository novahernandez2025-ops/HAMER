import json
import struct

import pytest
from fastapi.testclient import TestClient

from backend.app.glb_inspector import inspect_glb
from backend.app.main import app


def make_glb(document):
    chunk = json.dumps(document, separators=(",", ":")).encode("utf-8")
    chunk += b" " * ((4 - len(chunk) % 4) % 4)
    total = 12 + 8 + len(chunk)
    return struct.pack("<III", 0x46546C67, 2, total) + struct.pack("<II", len(chunk), 0x4E4F534A) + chunk


@pytest.fixture
def sample_glb():
    return make_glb({
        "asset": {"version": "2.0"},
        "scene": 0,
        "scenes": [{"nodes": [0]}],
        "nodes": [{"mesh": 0}],
        "meshes": [{"primitives": [{"attributes": {"POSITION": 0}}]}],
        "accessors": [{"count": 3, "type": "VEC3", "componentType": 5126}],
        "materials": [{}],
    })


def test_inspector_counts_minimal_glb(sample_glb):
    result = inspect_glb(sample_glb, "triangle.glb")
    assert result["glb_version"] == 2
    assert result["mesh_count"] == 1
    assert result["primitive_count"] == 1
    assert result["vertex_count"] == 3
    assert result["triangle_count"] == 1
    assert result["material_count"] == 1
    assert result["scene_count"] == 1


def test_inspector_rejects_invalid_header():
    with pytest.raises(ValueError, match="Cabecera"):
        inspect_glb(b"not a glb file at all", "bad.glb")


def test_inspector_rejects_truncated_chunk():
    data = struct.pack("<III", 0x46546C67, 2, 24) + struct.pack("<II", 32, 0x4E4F534A) + b"{}"
    with pytest.raises(ValueError, match="Chunk"):
        inspect_glb(data, "truncated.glb")


def test_api_analyze_returns_model_report(sample_glb):
    client = TestClient(app)
    response = client.post("/api/models/analyze", files={"file": ("triangle.glb", sample_glb, "model/gltf-binary")})
    assert response.status_code == 200
    assert response.json()["analysis"]["triangle_count"] == 1


def test_api_rejects_non_glb_extension():
    client = TestClient(app)
    response = client.post("/api/models/analyze", files={"file": ("model.obj", b"data", "text/plain")})
    assert response.status_code == 400
    assert response.json()["detail"] == "Solo se admiten archivos GLB."
