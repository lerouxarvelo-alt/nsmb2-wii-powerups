#include "Range.hpp"
static range::Range g;
static float state[256];
extern "C" int freezeDuration() { return ice::lifetime; }
extern "C" void reset(int stage) { g.init(stage); }
extern "C" void tick(int held,int pressed) { g.run(held,pressed); }
extern "C" float* readState() {
    int n=0;
    auto value=[&](float x){ state[n++]=x; };
    auto box=[&](ice::Box b){ value(b.x);value(b.y);value(b.r);value(b.h); };
    value(g.level); value(g.frame); box(g.p.body); value(g.p.facing); value(g.vx);
    value(g.grounded); value(g.p.pound); value(g.s.carrying()); value(g.fired);
    value(g.captures); value(g.grabbed); value(g.thrown); value(g.defeats);
    value(g.smashed); value(g.thawed);
    value(g.count);
    for(int i=0;i<g.count;++i) {
        auto& d=g.d[i]; box(d.t.body); value(int(d.t.kind)); value(d.gone); value(d.frozen);
    }
    for(auto& b:g.s.blocks) {
        box(b.body);value(int(b.phase));value(b.time);value(int(b.enemy.kind));value(b.cracking());
    }
    for(auto& s:g.s.shots) { box(s.body);value(s.life); value(s.dx); }
    for(auto& b:g.flashes) { value(b.x);value(b.y);value(b.start?g.frame-b.start:1000); }
    return state;
}
