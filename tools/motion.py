"""Read the supplied Wii carry and suit CHR0 v5 clips. Emit sampled rotations for the 3DS rig."""
import math, struct, hashlib, bisect
from pathlib import Path
ORDER = ('skl_root leg_l1 leg_l2 ankle_l1 leg_r1 leg_r2 ankle_r1 spin '
         'arm_l1 arm_l2 wrist_l1 arm_r1 arm_r2 wrist_r1 face_1').split()
ACTIONS = ('carryP_start','carryP_wait','carryP_waitL','carryP_waitR','carryP_walk','carry_throw','swim_throw')
FRAMES = (12,159,160,160,60,30,35)
DEFAULT = Path(__file__).resolve().parents[1]/'private/wii'
def get(b,p,fmt): return struct.unpack_from('>'+fmt,b,p)
def u(b,p): return get(b,p,'I')[0]
def check(ok,hint):
    if not ok: raise ValueError(hint)
def constant(x): return lambda t: x
def channel(b,ptr,mode,end):
    if mode in (4,5,6):
        step,base = (1.,0.) if mode==6 else get(b,ptr,'ff')
        v=get(b,ptr+(0 if mode==6 else 8), str(end+1)+'BHf'[mode-4])
        def linear(t):
            i=int(t)
            return base+step*(v[i]+(v[min(i+1,end)]-v[i])*(t-i))
        return linear
    check(1<=mode<=3,'unsupported channel')
    count=get(b,ptr,'H')[0]
    check(1<=count<=2048,'invalid key count')
    keys=[]
    if mode!=3: step,base=get(b,ptr+8,'ff')
    for i in range(count):
        if mode==1:
            w=u(b,ptr+16+4*i)
            pt=(w>>24,base+((w>>12)&4095)*step,((w+2048)%4096-2048)/32.)
        elif mode==2:
            time,v,slope=get(b,ptr+16+6*i,'HHh')
            pt=time/32.,base+v*step,slope/256.
        else:
            pt=get(b,ptr+8+12*i,'fff')
        check(not keys or keys[-1][0]<=pt[0], 'nonmonotonic track')
        keys.append(pt)
    times=[k[0] for k in keys]
    def cubic(t):
        i=bisect.bisect_right(times,t)
        if not i: return keys[0][1]
        if i==len(keys): return keys[-1][1]
        a,y,dy=keys[i-1]; c,z,dz=keys[i]
        span=c-a; q=(t-a)/span
        return y+(z-y)*(3-2*q)*q*q + span*q*(1-q)*((1-q)*dy-q*dz)
    return cubic

class Clip:
    def __init__(self,b,stand=None,player=True):
        check(b[:4]==b'CHR0' and u(b,8)==5,'expected a v5 CHR0')
        self.end,count,self.loop=get(b,32,'HHI')
        table=u(b,16);self.bones={}
        check(count==u(b,table+4) and 0<self.end<1024,'invalid clip table')
        for j in range(count):
            ent=table+24+16*j
            nameoff=table+u(b,ent+8); base=table+u(b,ent+12)
            name=b[nameoff:b.index(0,nameoff)].decode('ascii')
            flags=u(b,base+4); p=base+8
            tracks=[]
            for group,enc in enumerate(((flags>>25)&3,(flags>>27)&7,flags>>30)):
                axes=[]
                if flags & (1<<(22+group)):
                    iso=bool(flags&(16<<group))
                    for axis in ([2] if iso else range(3)):
                        if flags & (1<<(13+3*group+axis)):
                            fn=constant(get(b,p,'f')[0])
                        else:
                            fn=channel(b,base+u(b,p),enc,self.end)
                        axes.append(fn);p+=4
                    if iso: axes*=3
                else:
                    axes=[constant(0. if group else 1.)]*3
                tracks.extend(axes)
            self.bones[name]=tracks
        if stand is not None:
            missing=set(ORDER)-set(self.bones)
            check(missing=={'leg_l1','leg_r1','leg_l2','leg_r2'},'unexpected hold mask')
            for joint in missing:self.bones[joint]=stand.bones[joint]
        if player:check(set(ORDER)<=set(self.bones),'missing body track')
    def at(self,joint,t):
        return tuple(f(min(self.end,max(0.,t))) for f in self.bones[joint])
def read(folder=DEFAULT):
    for name,n in zip(ACTIONS,FRAMES):
        blob=(folder/'Animations'/'Ice-block selection'/(name+'.chr0')).read_bytes()
        clip=Clip(blob)
        check(clip.end==n and bool(clip.loop)==('wait' in name or 'walk' in name),'unexpected '+name)
        yield name,clip


def quaternion(r):
    x,y,z=(math.radians(v)*.5 for v in r)
    a,b,c=map(math.cos,(x,y,z));d,e,f=map(math.sin,(x,y,z))
    return d*b*c-a*e*f, a*e*c+d*b*f, a*b*f-d*e*c, a*b*c+d*e*f

def matrix(q):
    x,y,z,w=q
    return ((1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)),
            (2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)),
            (2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)))

def vector(m,v): return tuple(sum(a*b for a,b in zip(row,v)) for row in m)
def multiply(m,n): return tuple(tuple(vector(m,col)[i] for col in zip(*n)) for i in range(3))
def wrist(data):
    # The segment-scale-compensated chain uses its parent's scale for the
    # translation to the next joint, not for all descendant orientations.
    def hand(j):
        t=(0,0,0);r=((1,0,0),(0,1,0),(0,0,1));s=(1,1,1)
        for k in [0,7,j,j+1,j+2]:
            a=data[k];offset=vector(r,tuple(x*y for x,y in zip(s,a[6:])))
            t=tuple(x+y for x,y in zip(t,offset));s=a[:3];r=multiply(r,matrix(quaternion(a[3:6])))
        return t
    return tuple(.5*(a+b) for a,b in zip(hand(8),hand(11)))

def frame(c,t):
    data=[c.at(j,t) for j in ORDER]
    q=[round(v*32767) for row in data for v in quaternion(row[3:6])]
    # The Penguin course-clear jump reaches 43 stage units.
    units=getattr(c,'units',1024)
    t0=[round(v*units) for v in data[0][6:]]
    size=[round(v*16384) for row in data[8:14] for v in row[:3]]
    tips=[round(v*units) for v in wrist(data)]
    values=q+t0+size+tips
    check(len(values)==84 and all(-32768<=v<32768 for v in values),'out of range pose')
    return values

SUITS='P_wait P_run P_b_dash P_jump P_slip P_slip_jump P_slip_jump2 P_slip_to_stoop P_stoop P_swim P_paddle_1 P_paddle_2 P_carryP_start P_carryP_wait P_carryP_waitL P_carryP_waitR P_carryP_walk P_carry_throw PL_spin_jump spin_st spin_jump spin_jump2 spin_jump3 spin_jump_end spin_end P_hipat P_hipsr P_hiped P_wsld'.split()
TRANSITIONS='P_stoop_start P_turn P_turned P_b_dash2 P_hip_to_stoop P_low_walk PL_low_walk_start PL_low_walk P_door_walk P_stamp P_Sjump P_Sjump2 P_Sjumped P_star_roll P_tree_climb P_tree_start P_tree_wait P_tree_pose P_carry_walk P_carry_wait P_carry_waitL P_carry_waitR swim_pipe swim_fire_at swim_fire_at2 fire_at fire_at2 P_goal_puton_cap PL_goal_puton_cap'.split()
def suits(folder=DEFAULT):
    path=folder/'Animations'/'Suits'
    stand=Clip((path/'P_wait.chr0').read_bytes())
    for name in SUITS+TRANSITIONS:
        sub=path if name in SUITS else path.parent/'Transitions'
        c=Clip((sub/(name+'.chr0')).read_bytes(),stand if name=='P_carryP_wait' else None)
        if name=='P_goal_puton_cap':c.units=512
        yield name,c

def write(dst,source=DEFAULT):
    # Keep fixed-rate lift/idle values evaluated at their authored playback
    # times. Variable-rate travel uses shortest-path quaternion blends.
    with Path(dst).open('w') as out:
        def emit(s): print(s,file=out)
        emit('// Generated from local CHR0 resources by tools/motion.py')
        emit('namespace poses {')
        emit('struct Frame { short q[15][4], root[3], scale[6][3], wrists[3]; };')
        emit('struct Table { const Frame* frames; int last; };')
        table=[]
        for i,(name,c) in enumerate(read(source)):
            last=40 if i==0 else 318 if i==1 else c.end
            table.append('{'+name+','+str(last)+'}')
            emit('static constexpr Frame '+name+'[] = {')
            for t in range(last+1):
                values=frame(c,t*c.end/last)
                emit('  {'+','.join(map(str,values))+'},')
            emit('};')
        emit('static constexpr Table clips[] = {'+','.join(table)+'};')
        for name,c in suits(source):
            last=40 if name=='P_carryP_start' else 318 if name=='P_carryP_wait' else c.end
            emit('static constexpr Frame '+name+'_data[] = {')
            for t in range(last+1):
                values=frame(c,t*c.end/last)
                if name in ('P_carryP_waitL','P_carryP_waitR'):
                    values[61]-=round(3.06*1024)
                emit('  {'+','.join(map(str,values))+'},')
            emit('};')
            emit('static constexpr Table '+name+'={'+name+'_data,'+str(last)+'};')
        emit('static constexpr Table penguinCarry[] = {P_carryP_start,P_carryP_wait,P_carryP_waitL,P_carryP_waitR,P_carryP_walk,P_carry_throw,swim_throw};')
        # Y rotation for lift. One full turn is 65536 units. The body
        # returns to its normal facing on the last animation tick.
        emit('static constexpr short spin[41][2]={')
        for f in range(41):
            a=math.pi*(10000*f-125*f*(f+1))/32768. if f<40 else 0.
            emit('  {%d,%d},'%(round(math.sin(a)*32767),round(math.cos(a)*32767)))
        emit('};')
        emit('}')
if __name__=='__main__':
    import sys
    write(sys.argv[1],Path(sys.argv[2]) if len(sys.argv)>2 else DEFAULT)
