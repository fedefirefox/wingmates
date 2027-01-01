// WingMates | Ember hide | CC BY-NC 4.0 | https://creativecommons.org/licenses/by-nc/4.0/
// Pixel shader helper. Supply unskinned rest position and world position in cm.
// Rel is tangent-space normal. Supply an orthonormal world-space TBN frame.
// Look.x drives pigment and Look.y drives roughness. Much is in [0,1].
#ifndef WINGMATES_EMBER
#define WINGMATES_EMBER

struct WMGrain
{
    float H(float3 p){p=frac(p*float3(.1031,.1030,.0973)+.11);p+=dot(p,p.yzx+33.33);return frac((p.x+p.y)*p.z*7.1);}
    float4 N(float3 x)
    {
        float3 i=floor(x),f=x-i,u=f*f*(3.-2.*f),d=6.*f*(1.-f);
        float a=H(i),b=H(i+float3(1,0,0)),c=H(i+float3(0,1,0)),e=H(i+float3(1,1,0)),g=H(i+float3(0,0,1)),h=H(i+float3(1,0,1)),k=H(i+float3(0,1,1)),l=H(i+float3(1,1,1));
        float k1=b-a,k2=c-a,k3=g-a,k4=a-b-c+e,k5=a-c-g+k,k6=a-b-g+h,k7=b+c+g+l-a-e-h-k;
        return float4(a+k1*u.x+k2*u.y+k3*u.z+k4*u.x*u.y+k5*u.y*u.z+k6*u.z*u.x+k7*u.x*u.y*u.z,
            d*float3(k1+k4*u.y+k6*u.z+k7*u.y*u.z,k2+k5*u.z+k4*u.x+k7*u.z*u.x,k3+k6*u.x+k5*u.y+k7*u.x*u.y));
    }
};

float3 WMEmber(float3 At,float3 WorldCm,float3 Tangent,float3 Bitangent,
    float3 WorldNormal,float3 Rel,float Much,out float2 Look) {
WMGrain S;

Look=float2(.5,.5);
float3 ax=ddx(At),ay=ddy(At),dx=ddx(WorldCm),dy=ddy(WorldCm),N=WorldNormal;
float wide=max(length(ax),length(ay));
float s1=1.-smoothstep(.26,.70,wide*.26),s2=1.-smoothstep(.26,.70,wide*.75),s3=1.-smoothstep(.26,.70,wide*2.3);
if(Much<.01 || s1<.01)return Rel;
static const float3 F1=float3(.12,.26,.26),F2=float3(.40,.75,.75),F3=float3(1.6,2.3,2.3);
float4 n1=S.N(At*F1),n2=s2>.01?S.N(At*F2+17.):float4(.5,0.,0.,0.),n3=s3>.01?S.N(At*F3+41.):float4(.5,0.,0.,0.);
float rid=1.-abs(2.*n2.x-1.);float3 dr=n2.x>.5?-2.*n2.yzw:2.*n2.yzw;
float3 g=.80*s1*n1.yzw*F1+.13*s2*dr*F2+.055*s3*n3.yzw*F3;
Look=saturate(float2(.5+.55*s1*(n1.x-.5)+.42*s2*(rid-.6)+.30*s3*(n3.x-.5),.5+.75*s1*(n1.x-.5)-.35*s2*(rid-.6)));
float3 r1=cross(dy,N),r2=cross(N,dx);float det=dot(dx,r1);
float3 G=Much*(r1*dot(g,ax)+r2*dot(g,ay))/(abs(det)<1e-9?1e-9:det);G*=min(1.,.60/max(length(G),1e-5));
return normalize(float3(Rel.xy-float2(dot(Tangent,G),dot(Bitangent,G)),max(.30,Rel.z)));
}
float3 WMEmberColour(float3 Base,float2 Look,float Much) {
    return Base*lerp(1.,.52+.96*Look.x,saturate(Much));
}
float WMEmberRoughness(float Base,float2 Look,float Much) {
    return clamp(Base+Much*(.05+.42*(Look.y-.5)),.22,.95);
}
#endif
