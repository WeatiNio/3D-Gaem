#version 330 core

layout (location = 0) in vec3 a_pos;
layout (location = 1) in vec3 a_normal;

uniform mat4 model;

uniform mat4 projection;
uniform mat4 view;

out vec3 frag_normal;

void main() {
    vec4 world_position = model * vec4(a_pos, 1);

    frag_normal = mat3(model) * a_normal;
    gl_Position = projection * view * world_position;
}