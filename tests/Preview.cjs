// Browser-free smoke test for the exact WebAssembly embedded in a release.
const assert = require('node:assert/strict')
const fs = require('node:fs')

async function test() {
  const html = fs.readFileSync(process.argv[2] || 'build/Ice-Flower-Test.html', 'utf8')
  assert.ok(html.includes('Permission is hereby granted'))
  assert.doesNotMatch(html, /__WASM__|https?:\/\/|<script[^>]+src=/i)
  const data = html.match(/atob\('([A-Za-z0-9+/=]+)'\)/)
  assert.ok(data, 'Missing WebAssembly block')
  const {instance} = await WebAssembly.instantiate(Buffer.from(data[1], 'base64'), {})
  const game = instance.exports
  const state = () => new Float32Array(game.memory.buffer, game.readState(), 256)
  function step(n, held = 0, pressed = 0) {
    for (let i = 0; i < n; ++i) game.tick(held, i === 0 ? pressed : 0)
  }
  for (const [world, name] of ['Ground', 'Air', 'Water'].entries()) {
    game.reset(world)
    step(world === 1 ? 45 : 14, 0, 8)
    assert.equal(state()[0], world)
    assert.equal(state()[11], 1, 'Expected one shot')
    assert.equal(state()[12], 1, 'Expected a frozen target')
    if (world === 0) {
      step(20, 18)
      assert.equal(state()[10], 1, 'Expected a held block')
      step(90)
      assert.equal(state()[14], 1, 'Expected one throw')
    }
    step(200)
    assert.ok(state().every(Number.isFinite))
    console.log('PASS', name)
  }
  game.reset(0)
  step(14, 0, 8)
  const timer = 19 + 7 * state()[18] + 5 // State prefix, all actors, then the first block's timer
  const remaining = state()[timer]
  assert.ok(remaining > 0 && remaining <= game.freezeDuration())
  step(remaining - 1)
  assert.equal(state()[17], 0, 'Early thaw')
  step(1)
  assert.equal(state()[17], 1, 'Expected the target to thaw')
  console.log('PASS Ground ice lifetime', game.freezeDuration(), 'ticks')
}

test().catch(err => {
  console.error(err)
  process.exitCode = 1
})
