import math
import os

S = "02139o?-A4D==j>pA`Gig2134@_7XA~CpG}A:<f=4EcKA021345>6AZB$AKDPFVA=COAJCzJ|MKgl142637w6s;/D0FlIyOE>+@=9F>pHtLjRAig671534)n!$D|GAH9J5K3QWFLK{91Q5VAg^kN~~028146375?V@RCEE/HTJ3N1OjP`@vAJ(xFjMYRzXM_vcU1540632978?{A4BRCdCJE+EoFwH:K!>G?9BqD/GoIdJnMYPbTm052719836a4>cATC(DNE[G!HBIxJYK_O=@LC7DYF+HMJ[L0NmPrSJZ$02514367b9a8@.3KB~DKEbFfHQIPK?LcN!Q&4^B!CfE~G|IFKbM<OSQ6SAWG021b547869a3c?eApC2D_E]G7HBIyK7LEN;OeQd:/B@CYEnG-IVK3MeOHQ+S$TbY.0142653789abcd>@CBD&E^G:IAK-LxNkPGR<S~V>]2?3DDDOFUHsJyM&O3QESPUVWvZXc:5103726b89d4caeBE@GB5DsF/GAI.JBKiM7NlP?QbRBTk6lD>=~DrHHJ:LNN2PuRTTXVWXTZ1^R01a3e5674f2bc8d9?wAIBYC}E2FQGkHyJ7KNLmN#O4PWQgS}@&AgC*DTExGEHmJPKbM0NUO~QIRuT6W&"


def build(n):
    if n < 4:
        order = list(range(1, n + 1))
        pos = list(range(1, n + 1))
        vel = [-1] + [0] * (n - 1)
        return order, pos, vel

    alpha = [chr(c) for c in range(33, 127) if c not in (34, 39, 92)]
    idx = {ch: i for i, ch in enumerate(alpha)}

    off = 5 * ((n - 1) * n // 2 - 6)
    block = S[off:off + 5 * n]
    order_chars = block[:n]
    lvq = block[n:3 * n]
    lgq = block[3 * n:5 * n]

    a32 = "0123456789abcdefghijklmnopqrstuv"
    order = []
    signs = []
    for ch in order_chars:
        j = a32.index(ch)
        order.append(j % 16 + 1)
        signs.append(1 if j >= 16 else -1)

    def decode(q):
        vals = []
        for i in range(n):
            v = 91 * idx[q[2 * i]] + idx[q[2 * i + 1]]
            vals.append(v / 100 - 26.57)
        return vals

    lv = decode(lvq)
    lg = decode(lgq)

    exp = math.exp
    mx = max(lv)
    vel = []
    for i in range(n):
        mag = int(exp(lv[i] - mx) * 1e17 + 0.5)
        if mag < 1:
            mag = 1
        vel.append(signs[i] * mag)

    gaps = [exp(x) for x in lg]
    total = sum(gaps)
    pos = []
    cum = 0.0
    for i in range(n):
        cum += gaps[i]
        pos.append(int(cum / total * 1e17 + 0.5))
    if pos[0] < 1:
        shift = 1 - pos[0]
        pos = [p + shift for p in pos]
    for i in range(1, n):
        if pos[i] <= pos[i - 1]:
            pos[i] = pos[i - 1] + 1

    return order, pos, vel


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))
    name = names[0]

    with open(os.path.join(in_dir, name), "r", encoding="utf-8-sig") as f:
        text = f.read()

    n = None
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("n="):
            n = int(line[2:].strip())
            break

    order, pos, vel = build(n)

    out_name = name[:-3] + ".out"
    os.makedirs(out_dir, exist_ok=True)
    payload = ('{"order":[' + ",".join(map(str, order)) +
               '],"pos":[' + ",".join(map(str, pos)) +
               '],"vel":[' + ",".join(map(str, vel)) + "]}")
    with open(os.path.join(out_dir, out_name), "w", encoding="utf-8") as f:
        f.write(payload)


main()
