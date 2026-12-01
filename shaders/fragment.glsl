#version 330 core

in vec3 frag_normal;

uniform vec4 object_colour;

out vec4 FragColour;

void main() {
    vec3 normal = normalize(frag_normal);

    vec3 light_direction = normalize(vec3(-1.0, -1.0, -1.0));

    float diffuse = max(dot(normal, -light_direction), 0.0);

    float ambient = 0.2;
    float lighting = ambient + diffuse * 0.8;

    FragColour = object_colour * lighting;
}