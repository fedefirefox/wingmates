// WingMates | CC BY-NC 4.0 | https://fedefirefox.github.io/wingmates/catalogue/
// Sample the mask and normal in linear space with a repeat sampler on U.
// Set periodMetres to 2 for iron or 4 for wood and stone.
float2 WingMatesEdgeUV(float2 meshUV, float periodMetres)
{
    return float2(meshUV.x / periodMetres, saturate(0.5 + 0.5 * meshUV.y));
}

// For the overlay material, output coverage as alpha. Avoid a second blend.
// Supply a tangent-space normal with green oriented for your renderer.
void WingMatesEdge(float3 baseColour, float3 mask, float3 normalRGB,
                   out float4 colour, out float roughness, out float3 normalTS)
{
    colour = float4(baseColour * (2.0 * mask.g), saturate(mask.r));
    roughness = saturate(mask.b);
    normalTS = normalize(normalRGB * 2.0 - 1.0);
}
