"""Deterministic incremental contribution checks for a fictional case."""

def net(n, contribution, fixed):
    return n * contribution - fixed

def breakeven(fixed, contribution):
    if contribution <= 0:
        raise ValueError("Contribution per job must be positive")
    return (fixed + contribution - 1) // contribution

scenarios = [
    # contribution, fixed, capacity, example volume, net at cap, net at example, threshold
    (52,6000,95,95,-1060,-1060,116),
    (52,1800,50,40,800,280,35),
    (34,6000,95,95,-2770,-2770,177),
    (34,1800,50,40,-100,-440,53),
]
for margin,fixed,cap,volume,cap_net,example,threshold in scenarios:
    assert net(cap,margin,fixed) == cap_net
    assert net(volume,margin,fixed) == example
    assert breakeven(fixed,margin) == threshold
    assert net(threshold-1,margin,fixed) < 0 <= net(threshold,margin,fixed)
    print(margin, fixed, cap, cap_net, example, threshold)
assert 52-18 == 34 and 1800/50 == 36
assert net(140,52,6000) == 1280
assert net(34,52,1800) == -32 and net(35,52,1800) == 20
assert net(0,0,0) == 0
assert net(50,36,1800) == 0

