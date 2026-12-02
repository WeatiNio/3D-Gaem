import numpy as np
import assimp_py as assimp

from engine.graphics.mesh import Mesh

def load_node(node, scene, meshes, parent_transform):
    local_transform = np.array(node.transformation, dtype=np.float32)

    transform = parent_transform @ local_transform

    for mesh_index in node.mesh_indices:
        mesh = scene.meshes[mesh_index]

        vertices = []

        for i in range(0, len(mesh.vertices), 3):
            position = mesh.vertices[i:i+3]
            normal = mesh.normals[i:i+3]

            vertices.extend([*position, *normal])

        indices = list(mesh.indices)

        meshes.append(Mesh(vertices, indices, transform))

    for child in node.children:
        load_node(child, scene, meshes, transform)

def load_model(path):
    scene = assimp.import_file(
        path,
        assimp.Process_Triangulate
    )

    meshes = []

    scale = np.identity(4, dtype=np.float32) * 0.01
    scale[3, 3] = 1.0

    load_node(
        scene.root_node,
        scene,
        meshes,
        scale
    )

    return meshes