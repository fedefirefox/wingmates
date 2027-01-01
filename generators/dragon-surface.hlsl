// WingMates | CC BY-NC 4.0 | https://creativecommons.org/licenses/by-nc/4.0/
// Original contributions only. See the dragon guide for input spaces and credits.
#ifndef WM_DRAGON_SURFACE
#define WM_DRAGON_SURFACE
// Supply rest coordinates in centimetres, X forward, Y left, Z up.
// For a flying GLB mesh before the Metres transform use float3(p.x,-p.z,p.y).
struct WMHideNoise
{
    float H(float3 p){p=frac(p*.1031);p+=dot(p,p.zyx+31.32);return frac((p.x+p.y)*p.z);}
    float N(float3 p){float3 i=floor(p),f=p-i;f=f*f*(3.-2.*f);return lerp(lerp(lerp(H(i),H(i+float3(1,0,0)),f.x),lerp(H(i+float3(0,1,0)),H(i+float3(1,1,0)),f.x),f.y),lerp(lerp(H(i+float3(0,0,1)),H(i+float3(1,0,1)),f.x),lerp(H(i+float3(0,1,1)),H(i+float3(1,1,1)),f.x),f.y),f.z);}
};

// Extra relief for the finished GLB base colours. Look = metal, roughness, coat, scale coverage.
float3 WMDragonSurface(float3 Base, float3 Rest, float Gap, float Sky,
    float Metal,float Rough,float Coat,out float4 Look) {
    WMHideNoise G;
    float big=G.N(Rest*.013)*.6+G.N(Rest*.041)*.4-.5;
    float fine=G.N(Rest*.33);
    float gap=smoothstep(.12,.70,Gap);
    float3 color=Base*(1.+.75*min(0.,big)*2.)*(.80+.40*fine);
    color*=lerp(.30,1.,saturate(Sky*1.08))*(1.-.48*gap);
    Look=saturate(float4(Metal*(1.-gap),lerp(Rough,.78,gap)+.10*(fine-.5),
                         Coat*(1.-gap)*lerp(.35,1.,saturate(Sky*1.3)),1.-gap));
    return saturate(color);
}
// Optional full palette variant for untinted red, yellow and grey source maps.
// Pic must be linear RGB. Variant 0 blue, 1 black, 2 golden. Slot 0 hide, 1 head,
// 2 wing, 3 neck, 4 horn. Mark = underside, Run = horn length fraction.
float3 WMDragonPalette(float3 Pic, float3 Rest, float Mark, float Run, float Gap,
    float Sky, int Variant, int Slot, out float4 Look) {
    WMHideNoise G;
    float Own=Slot==4?2.:(Slot==3?1.:0.);
    float Under=Slot==3?1.:0., Horns=Slot==2?0.:1.;
    float Tone=Slot==1?.085:(Slot==2?.075:.055), BellyTone=.42,HornTone=Slot==1?.60:.30;
    float LowA=Slot==1?.6:(Slot==2?5.:.20),LowB=Slot==1?.90:(Slot==2?6.:.44);
    float Scales=Slot==2?.25:1.;
    float Metal=Slot==2?.12:(Variant==2?.45:(Variant==1?.25:.3));
    float Rough=Slot==2?.58:(Variant==2?.47:(Variant==1?.34:.38));
    float Coat=Slot==2?.04:(Variant==2?.1:(Variant==1?.55:.32));
    float3 Deep=Variant==2?float3(0.07,0.024,0.0045):(Variant==1?float3(0.0012,0.0013,0.0019):float3(0.002,0.008,0.052));
    float3 Main=Variant==2?float3(0.43,0.182,0.027):(Variant==1?float3(0.0062,0.007,0.0105):float3(0.014,0.135,0.54));
    float3 High=Variant==2?float3(0.76,0.42,0.1):(Variant==1?float3(0.021,0.025,0.037):float3(0.07,0.47,0.93));
    float3 BellyDeep=Variant==2?float3(0.16,0.078,0.023):(Variant==1?float3(0.005,0.005,0.006):float3(0.014,0.06,0.18));
    float3 Belly=Variant==2?float3(0.54,0.335,0.125):(Variant==1?float3(0.021,0.021,0.025):float3(0.18,0.5,0.79));
    float3 HornDeep=Variant==2?float3(0.085,0.058,0.036):(Variant==1?float3(0.012,0.011,0.01):float3(0.03,0.068,0.12));
    float3 Horn=Variant==2?float3(0.56,0.47,0.34):(Variant==1?float3(0.135,0.122,0.105):float3(0.48,0.77,0.87));
    if(Slot==2 && Variant!=0) Deep=Variant==2?float3(0.05,0.015,0.004):float3(0.0014,0.0013,0.0017);
    if(Slot==2 && Variant!=0) Main=Variant==2?float3(0.33,0.125,0.022):float3(0.0085,0.0075,0.0095);
    if(Slot==2 && Variant!=0) High=Variant==2?float3(0.62,0.3,0.07):float3(0.022,0.017,0.021);
float l = dot(Pic,float3(.25,.55,.20)), top = max(Pic.r,max(Pic.g,Pic.b)), low = min(Pic.r,min(Pic.g,Pic.b));
float free = saturate(1.-Own);
float horn = Horns*free*(1.-smoothstep(.34,.56,(top-low)/max(top,.001)))*(1.-.8*smoothstep(.35,.85,Mark));
float belly = max(free*(1.-horn)*smoothstep(LowA,LowB,Pic.g/max(Pic.r,.001)),Under*smoothstep(.35,.85,Mark));
float t = lerp(.62,saturate(l/Tone*.62),free), over = free*saturate(l/Tone-.9)*.6;
float gap = smoothstep(.12,.70,Gap)*Scales*(1.-horn)*(1.-.45*belly);
float big = G.N(Rest*.013)*.6+G.N(Rest*.041)*.4-.5, fine = G.N(Rest*.33);
float3 c = lerp(Deep,Main,smoothstep(0.,.62,t)); c = lerp(c,High,saturate(over+max(0.,big)*.55)); c *= (1.+.75*min(0.,big)*2.)*(.80+.40*fine);
c = lerp(c,lerp(BellyDeep,Belly,lerp(.62,saturate(l/BellyTone),free))*(.86+.28*fine),belly);
c = lerp(c,lerp(HornDeep,Horn,saturate(l/HornTone))*(.80+.40*fine),horn);
if (Own>1.5) { float s = saturate(Run*1.25-.18+.16*(big+fine-.5)); c = lerp(HornDeep,Horn,s*s*(3.-2.*s))*(.78+.44*fine); }
c = lerp(c,lerp(Deep*.55,c*.52,.72),gap*.85);
c *= lerp(.30,1.,saturate(Sky*1.08));
float bone = max(horn,Own>1.5?1.:0.);
Look = float4(Metal*(1.-bone)*(1.-.75*belly)*(1.-gap),lerp(lerp(Rough,.50,bone),.78,gap)+.10*(fine-.5),Coat*(1.-gap)*lerp(1.,.55,belly)*lerp(.35,1.,saturate(Sky*1.3)),1.-gap);
return saturate(c);
}
float3 WMDragonNormal(float3 Shape,float3 Fine,float Relief,float Small,float4 Look) {
float2 xy = Shape.xy*Relief + Fine.xy*Small*lerp(.35,1.,Look.w);
return normalize(float3(xy,max(.45,Shape.z)));
}
float3 WMDragonEye(float3 Rest,float3 Inner,float3 Outer,float Sky) {
float3 c = Rest.y>0.?float3(420.05,17.62,534.16):float3(418.38,-19.0,534.99); float3 d = normalize(Rest-c); if (Rest.y<0.) d.y = -d.y;
float3 g = normalize(float3(.62,.78,.03)), s = normalize(cross(float3(0,0,1),g)), h = cross(g,s); float2 q = float2(dot(d,s),dot(d,h)); float a = length(q), ahead = dot(d,g);
float turnd = atan2(q.y,q.x), ray = .5+.5*sin(turnd*61.+7.*sin(turnd*9.)), ray2 = .5+.5*sin(turnd*23.+a*40.);
float3 iris = lerp(Inner,Outer,smoothstep(.16,.60,a))*(.62+.38*ray*ray2+.35*smoothstep(.10,.30,a)*(1.-smoothstep(.30,.42,a)));
float slit = 1.-smoothstep(.028,.050,abs(q.x)/max(.02,sqrt(saturate(1.-q.y*q.y/.30)))); slit *= 1.-smoothstep(.48,.56,abs(q.y));
iris *= 1.-.985*slit; float edge = smoothstep(.60,.68,a); float3 white = Outer*.10;
return (ahead<0.?white:lerp(iris,white,edge))*lerp(.25,1.,saturate(Sky*1.4));
}
// Coiled GLBs have morph targets in this order. Use instead of playing the Rest clip.
float3 WMRestWeights(float Seconds,float Period,float Every,float Phase) {
    float p=frac(Seconds/max(Period,.001)+Phase);
    float s=p<.4?.5-.5*cos(p/.4*3.14159265):(p<.88?.5+.5*cos((p-.4)/.48*3.14159265):0.);
    float t=frac(Seconds/max(Every,.001)+.37)*Every;
    float k=smoothstep(0.,.55,t)*(1.-smoothstep(.85,1.9,t));
    return float3(s,k,4.*k*(1.-k));
}
// Separate vertex offset for custom geometry. Use Z-up vectors, centimetres.
// Outward is a unit normal, Own is 2 for spikes and 0 elsewhere.
float3 WMDragonOffset(float3 Rest,float3 Outward,float Own,float Breath,float3 Go,float Bulge,float3 Weights) {
    float chest=exp(-pow(abs((Rest.x-20.)/130.),2.));
    float high=smoothstep(110.,230.,Rest.z),wing=smoothstep(60.,140.,abs(Rest.y));
    float3 swell=(Own>1.5?float3(0,0,1):Outward)*chest*high;
    return lerp(swell,float3(0,0,.55),wing)*Breath*Weights.x+Go*Weights.y+Outward*Bulge*Weights.z;
}
#endif
