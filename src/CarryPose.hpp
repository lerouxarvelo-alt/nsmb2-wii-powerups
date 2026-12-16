#pragma once
#include "WiiTracks.hpp"

// Map by the game's bone index table. This survives the 3DS additions
// (hat, hair, tail, hand shapes) without changing those meshes.
namespace poses {
using ice::Motion;
using ice::Act;
struct Sample {
    const Frame *a,*b;
    float t;
    explicit Sample(const Motion& m,bool penguin=false):
        Sample((penguin?penguinCarry:clips)[unsigned(m.action)],m.frame) {}
    Sample(const Table& s,float frame) {
        const float f=ice::clamp(frame,0,float(s.last));
        int i=int(f);
        a=s.frames+i;
        b=i<s.last?a+1:a;
        t=f-i;
    }
    float blend(short x,short y) const {return x+(y-x)*t;}
    float hand(int i) const {return blend(a->wrists[i],b->wrists[i])*(1.f/1024);}
    // Shortest arc normalized linear interpolation. Division by the norm
    // squared also cancels quantization error in the source quaternion.
    void rotate(int joint,Mtx34& m) const {
        const short* u=a->q[joint]; const short* v=b->q[joint];
        float dot=0;
        for(int i=0;i<4;++i) dot+=float(u[i])*v[i];
        float k=dot<0?-t:t;
        float x=(1-t)*u[0]+k*v[0],y=(1-t)*u[1]+k*v[1];
        float z=(1-t)*u[2]+k*v[2],w=(1-t)*u[3]+k*v[3];
        float f=2.f/(x*x+y*y+z*z+w*w);
        auto& r=m.rows;
        r[0][0]=1-f*(y*y+z*z); r[0][1]=f*(x*y-z*w); r[0][2]=f*(x*z+y*w);
        r[1][0]=f*(x*y+z*w); r[1][1]=1-f*(x*x+z*z); r[1][2]=f*(y*z-x*w);
        r[2][0]=f*(x*z-y*w); r[2][1]=f*(y*z+x*w); r[2][2]=1-f*(x*x+y*y);
    }
    float scale(int j,int k) const {return blend(a->scale[j][k],b->scale[j][k])*(1.f/16384);}
};
inline void yaw(float& x,float& z,int age) {
    float s=spin[age][0]*(1.f/32767),c=spin[age][1]*(1.f/32767);
    float v=x*c+z*s;z=z*c-x*s;x=v;
}
inline float horizontal(const Motion& m,const MarioModel& rig,bool penguin=false) {
    Sample samp(m,penguin);
    float x=samp.hand(0),z=samp.hand(2);
    if(m.lifting())yaw(x,z,m.age);
    auto& base=rig.baseMtxSRT.rows[0];
    return x*base[0]+z*base[2];
}
inline void apply(const Motion& m,MarioModel& rig,SkeletalModelWrapper& dst,bool penguin=false) {
    Sample samp(m,penguin);
    const bool air=m.air && !m.throwing();
    for(int j=0;j<15;++j) {
        if(air && j>0 && j<7)continue; // native kick and jump legs
        int id=rig.boneIdxs[7+j];
        if(id<0 || id>=22)continue;
        Mtx34 mat;
        dst.getBoneLocalTransformMatrix(mat,id);
        samp.rotate(j,mat);
        if(j==0) {
            float k=rig.curPowerupId==Powerup::cSmall?.68f:1.f;
            for(int i=0;i<3;i++)
                mat.rows[i][3]=samp.blend(samp.a->root[i],samp.b->root[i])*(1.f/1024)*k;
            if(m.lifting())for(int i=0;i<4;++i)yaw(mat.rows[0][i],mat.rows[2][i],m.age);
        }
        dst.setBoneLocalTransformMatrix(id,mat);
        if(j>=8 && j<14)
            dst.setBoneLocalTransformScale(id,Vec3f(samp.scale(j-8,0),samp.scale(j-8,1),samp.scale(j-8,2)));
    }
}
} // namespace poses
