import math
from typing import Dict, List

# ---------------- Global params ----------------
H = 180.0  # height
# silhouette key radii (mm)
R_base_attach = 42.0  # body radius where it meets the base (not the lotus)
R_belly = 65.0
R_neck_min = 50.0  # -> Ø ~100 mm (within 9-11 cm)
R_top = 75.0  # -> Ø 150 mm

# anchor heights (mm) for silhouette control points
Z0, Z1, Z2, Z3 = 0.0, 0.40 * H, 0.78 * H, H

# wall & base
WALL = 2.0
BASE_THK = 2.0

# Gyroid melody
GYR_PERIOD = 20.0
GYR_AMP = 0.9
KEEP_WALL = True
GYR_TWIST_TURNS = 0.65

AMP_CYCLES = 2.0
AMP_FRAC = 0.35
AMP_PHASE_DEG = -20.0

PER_CYCLES = 1.0
PER_FRAC = 0.12

# 200 harmonic
HARM_N = 200
HARM_AMP = 0.18
PHI = (math.sqrt(5.0) - 1.0) / 2.0
BAND_CENTER = PHI * H
BAND_HEIGHT = 50.0
HARM_Z_DRIFT = 0.15  # turns

# Rim-only twist (~160° near top 25%)
RIM_TWIST_DEG = 160.0
RIM_TWIST_START = 0.75 * H

# Mesh resolution (theta high to resolve 200 features on a large rim)
N_TH = 840
N_Z = 200

# ---------------- Lotus-like base ----------------
# 顶面采用“内低外高”的弧面；把内缘抬到 >0，避免与花瓶底盘共面，利于连接带成形
LEAF_TOP_Z = 0.0  # 仅作参考基线
LEAF_ATTACH_Z = 0.8  # 内缘顶面高度（连接花瓶外底环的目标高度，>0 避免共面）
LEAF_BOT_Z = -6.0  # 底面基线（厚度约 6 mm）
LEAF_RISE = 7.0  # 外缘相对内缘的上翘量
LEAF_EDGE_WOBBLE = 1.2  # 外缘随瓣起伏的附加上翘
LEAF_TOP_EXP = 1.8  # 径向插值指数（>1 更贴近内缘平缓、外缘更翘）
LEAF_UNDER_SAG = 0.6  # 底面轻微下垂，让厚度更自然

LEAF_BASE_R = 120.0  # 荷叶外缘总体半径
LEAF_LOBES = 12  # 花瓣数（波瓣数）
LEAF_W1 = 0.18  # 一阶瓣形幅度
LEAF_W2 = 0.07  # 二阶微修饰
LEAF_R_INNER = R_base_attach + 2.0  # 与瓶身有一定重叠
LEAF_BLEND_R = R_base_attach + 6.0  # 与瓶身连接/过渡的内缘目标半径

# === 新增/调整参数（放在荷叶参数区附近） ===
EDGE_LIP_WIDTH = 10.0  # 上翘唇边的径向作用宽度 (mm)，越大过渡越宽
EDGE_LIP_Z = 6.0  # 外缘额外抬升高度 (mm)，决定“对z轴翘起”的强弱
EDGE_LIP_EXP = 1.8  # 上翘曲率，越大越靠近外缘更陡

LEAF_THK_INNER = 5.5  # 内缘处（靠瓶）厚度 (mm)
LEAF_THK_OUTER = 6.5  # 外缘处厚度 (mm)，外沿稍厚以抗形变

# ——把底面改成与桌面同一平面——
LEAF_BOT_Z = 0.0  # 底面统一放到 z=0，保证“底座平的”

# ——顶面形状控制：中间鼓 + 外缘上翘——
DOME_Z = 3.5  # 中部鼓起幅度（中间最高，内/外缘为0）
DOME_EXP = 1.8  # 鼓起曲率，越大越尖

EDGE_LIP_WIDTH = 10.0  # 外缘“唇边”上翘的径向作用宽度
EDGE_LIP_Z = 6.0  # 外缘额外抬升（越大越“翘边”）
EDGE_LIP_EXP = 1.8  # 唇边曲率

LEAF_THK_INNER = 5.0  # 仅作为安全厚度下限的参考（顶面会高于0）
LEAF_THK_OUTER = 6.0  # 仅作参考（底面已固定为0）


# ---------------- Text on base (standing up) ----------------
WORDS = [
    ("200-DAY", 3.2),  # 最高
    (" ANNIVERSARY ", 1.8),
    (" DESIGNED BY ", 1.8),
    (" CONGYE WANG", 2.4),  # 次高
]
PIX_W = 1.0
PIX_H = 0.9
COL_GAP = 1

# 文字环移到靠近瓶身的位置（紧邻内缘），并自动贴合弧面高度
TEXT_RING_R = LEAF_BLEND_R + 4.0  # 靠近花瓶
TEXT_Z_CLEAR = 0.15  # 文字底面与叶面留微小间隙避免Z冲突
TEXT_ARC_SPAN_DEG = 324.0

# Output path
OUT_PATH = "./gyroid_melody_200_lotusbase_twistedrim_text.stl"

TAU = 2.0 * math.pi

# 3x5 dot font
GL: Dict[str, List[str]] = {}


def add_g(ch: str, rows: List[str]):
    GL[ch] = rows


# digits
add_g("0", ["XXX", "X.X", "X.X", "X.X", "XXX"])
add_g("1", ["..X", "..X", "..X", "..X", "..X"])
add_g("2", ["XXX", "..X", "XXX", "X..", "XXX"])
add_g("3", ["XXX", "..X", "XXX", "..X", "XXX"])
add_g("4", ["X.X", "X.X", "XXX", "..X", "..X"])
add_g("5", ["XXX", "X..", "XXX", "..X", "XXX"])
add_g("6", ["XXX", "X..", "XXX", "X.X", "XXX"])
add_g("7", ["XXX", "..X", "..X", "..X", "..X"])
add_g("8", ["XXX", "X.X", "XXX", "X.X", "XXX"])
add_g("9", ["XXX", "X.X", "XXX", "..X", "XXX"])
# letters
add_g("A", [".X.", "X.X", "XXX", "X.X", "X.X"])
add_g("B", ["XX.", "X.X", "XX.", "X.X", "XX."])
add_g("C", ["XXX", "X..", "X..", "X..", "XXX"])
add_g("D", ["XX.", "X.X", "X.X", "X.X", "XX."])
add_g("E", ["XXX", "X..", "XXX", "X..", "XXX"])
add_g("G", ["XXX", "X..", "X.X", "X.X", "XXX"])
add_g("I", ["XXX", "..X", "..X", "..X", "XXX"])
add_g("N", ["X.X", "XXX", "X.X", "X.X", "X.X"])
add_g("O", ["XXX", "X.X", "X.X", "X.X", "XXX"])
add_g("R", ["XX.", "X.X", "XX.", "X.X", "X.X"])
add_g("S", ["XXX", "X..", "XXX", "..X", "XXX"])
add_g("V", ["X.X", "X.X", "X.X", "X.X", ".X."])
add_g("W", ["X.X", "X.X", "X.X", "XXX", "X.X"])
add_g("Y", ["X.X", "X.X", ".X.", ".X.", ".X."])
add_g("-", ["...", "...", "XXX", "...", "..."])
add_g(" ", ["...", "...", "...", "...", "..."])


# ---------------- Helpers ----------------
def clamp(x, lo, hi):
    return lo if x < lo else (hi if x > hi else x)


def smoothstep(a, b, x):
    if x <= a:
        return 0.0
    if x >= b:
        return 1.0
    t = (x - a) / (b - a)
    return t * t * (3 - 2 * t)


def cubic_interp(z, zs, rs):
    r0, r1, r2, r3 = rs
    z0, z1, z2, z3 = zs
    m0 = (r1 - r0) / (z1 - z0 + 1e-9)
    m1 = (r2 - r0) / (z2 - z0 + 1e-9) * 0.5 + (r2 - r1) / (z2 - z1 + 1e-9) * 0.5
    m2 = (r3 - r1) / (z3 - z1 + 1e-9) * 0.5 + (r3 - r2) / (z3 - z2 + 1e-9) * 0.5
    m3 = (r3 - r2) / (z3 - z2 + 1e-9)
    if z <= z1:
        t = (z - z0) / (z1 - z0 + 1e-9)
        a = 2 * t**3 - 3 * t**2 + 1
        b = t**3 - 2 * t**2 + t
        c = -2 * t**3 + 3 * t**2
        d = t**3 - t**2
        return a * r0 + b * (z1 - z0) * m0 + c * r1 + d * (z1 - z0) * m1
    elif z <= z2:
        t = (z - z1) / (z2 - z1 + 1e-9)
        a = 2 * t**3 - 3 * t**2 + 1
        b = t**3 - 2 * t**2 + t
        c = -2 * t**3 + 3 * t**2
        d = t**3 - t**2
        return a * r1 + b * (z2 - z1) * m1 + c * r2 + d * (z2 - z1) * m2
    else:
        t = (z - z2) / (z3 - z2 + 1e-9)
        a = 2 * t**3 - 3 * t**2 + 1
        b = t**3 - 2 * t**2 + t
        c = -2 * t**3 + 3 * t**2
        d = t**3 - t**2
        return a * r2 + b * (z3 - z2) * m2 + c * r3 + d * (z3 - z2) * m3


def R_profile(z):
    return cubic_interp(
        z, (0.0, Z1, Z2, H), (R_base_attach, R_belly, R_neck_min, R_top)
    )


def gyroid_value(x, y, z):
    per_scale = 1.0 + PER_FRAC * math.sin(TAU * PER_CYCLES * (z / H))
    period = max(1e-3, GYR_PERIOD * per_scale)
    k = 2.0 * math.pi / period
    phi = 2.0 * math.pi * GYR_TWIST_TURNS * (z / H)
    X = k * x + 0.9 * phi
    Y = k * y + 0.7 * phi
    Z = k * z
    return (
        math.sin(X) * math.cos(Y)
        + math.sin(Y) * math.cos(Z)
        + math.sin(Z) * math.cos(X)
    )


def smooth_band(z, zc, half):
    dz = abs(z - zc)
    if dz >= half:
        return 0.0
    t = dz / half
    return 0.5 * (1.0 + math.cos(math.pi * t))


def triangulate(grid, reverse=False):
    nz = len(grid) - 1
    nth = len(grid[0])
    V = []
    idx = [[0] * nth for _ in range(nz + 1)]
    for j in range(nz + 1):
        for i in range(nth):
            idx[j][i] = len(V)
            V.append(grid[j][i])
    F = []
    for j in range(nz):
        for i in range(nth):
            i2 = (i + 1) % nth
            a = idx[j][i]
            b = idx[j][i2]
            c = idx[j + 1][i2]
            d = idx[j + 1][i]
            if not reverse:
                F.append((a, b, c))
                F.append((a, c, d))
            else:
                F.append((a, c, b))
                F.append((a, d, c))
    return V, F


def connect_rings(F, ring1, ring2, reverse=False):
    n = len(ring1)
    for i in range(n):
        i2 = (i + 1) % n
        a = ring1[i]
        b = ring1[i2]
        c = ring2[i2]
        d = ring2[i]
        if not reverse:
            F.append((a, b, c))
            F.append((a, c, d))
        else:
            F.append((a, c, b))
            F.append((a, d, c))


def fan_to_center(V, F, ring, center_pt, reverse=False):
    cidx = len(V)
    V.append(center_pt)
    n = len(ring)
    for i in range(n):
        i2 = (i + 1) % n
        a = ring[i]
        b = ring[i2]
        c = cidx
        if not reverse:
            F.append((a, b, c))
        else:
            F.append((a, c, b))


# ---------------- Vase body with rim twist and harmonics ----------------
def build_vase_body():
    thetas = [TAU * i / N_TH for i in range(N_TH)]
    zs = [H * j / N_Z for j in range(N_Z + 1)]
    outer = [[None] * N_TH for _ in range(N_Z + 1)]
    inner = [[None] * N_TH for _ in range(N_Z + 1)]

    for j, z in enumerate(zs):
        Rb = R_profile(z)
        amp_mod = 1.0 + AMP_FRAC * math.sin(
            TAU * AMP_CYCLES * (z / H) + math.radians(AMP_PHASE_DEG)
        )
        mask = smooth_band(z, BAND_CENTER, BAND_HEIGHT / 2.0)
        harm_phase = TAU * HARM_Z_DRIFT * (z / H)
        rim_twist = math.radians(RIM_TWIST_DEG) * smoothstep(RIM_TWIST_START, H, z)

        for i, th in enumerate(thetas):
            th_eff = th + rim_twist
            x0 = Rb * math.cos(th)
            y0 = Rb * math.sin(th)
            g = gyroid_value(x0, y0, z) / 3.0
            harmonic = HARM_AMP * mask * math.cos(HARM_N * th + harm_phase)

            Rout = Rb + GYR_AMP * amp_mod * (g + harmonic)
            Rin = (Rb - WALL) - (
                GYR_AMP * amp_mod * (g + harmonic) if KEEP_WALL else 0.0
            )

            xo = Rout * math.cos(th_eff)
            yo = Rout * math.sin(th_eff)
            xi = Rin * math.cos(th_eff)
            yi = Rin * math.sin(th_eff)
            outer[j][i] = (xo, yo, z)
            inner[j][i] = (xi, yi, z)

    V_out, F_out = triangulate(outer, reverse=False)

    # inner from BASE_THK upward
    j0 = max(0, int(round((BASE_THK / H) * N_Z)))
    inner_slice = inner[j0:]
    V_in, F_in = triangulate(inner_slice, reverse=True)

    V = V_out + V_in
    F = F_out + [(a + len(V_out), b + len(V_out), c + len(V_out)) for (a, b, c) in F_in]

    # top rim bridge
    outer_top = [len(V_out) - N_TH + i for i in range(N_TH)]
    inner_top = [len(V) - N_TH + i for i in range(N_TH)]
    connect_rings(F, outer_top, inner_top, reverse=False)

    # base annulus at z=BASE_THK
    outer_bt = [j0 * N_TH + i for i in range(N_TH)]
    inner_bt = [len(V_out) + i for i in range(N_TH)]
    connect_rings(F, outer_bt, inner_bt, reverse=True)

    # solid bottom disk at z=0 (kept, seals interior)
    outer_bottom = [i for i in range(N_TH)]
    fan_to_center(V, F, outer_bottom, (0.0, 0.0, 0.0), reverse=True)

    return V, F


# ---------------- Lotus geometry helpers ----------------
def leaf_radius(theta):
    # 外缘半径（带 1、2 次波瓣）
    return LEAF_BASE_R * (
        1.0
        + LEAF_W1 * math.cos(LEAF_LOBES * theta)
        + LEAF_W2 * math.cos(2 * LEAF_LOBES * theta)
    )


# === 顶面高度：从内缘到外缘再“对z轴”上翘 ===
def leaf_top_z(theta, r):
    """顶面：内→外单调抬升 + 中部鼓起 + 外缘唇边统一上翘（对z轴上翘）"""
    r_in = LEAF_BLEND_R
    r_out = max(LEAF_R_INNER, leaf_radius(theta))
    s = clamp((r - r_in) / max(1e-6, r_out - r_in), 0.0, 1.0)

    # 基础抬升（可带少量瓣形起伏；如只要纯上翘，把 LEAF_EDGE_WOBBLE 设 0.0）
    base = LEAF_ATTACH_Z + (
        LEAF_RISE + LEAF_EDGE_WOBBLE * math.cos(LEAF_LOBES * theta)
    ) * (s**LEAF_TOP_EXP)

    # 中段“鼓起”：s=0/1 为 0，中间最大
    dome = DOME_Z * (math.sin(math.pi * s) ** DOME_EXP)

    # 外缘唇边上翘：靠近 r_out 的一圈再抬高
    lip = EDGE_LIP_Z * (smoothstep(r_out - EDGE_LIP_WIDTH, r_out, r) ** EDGE_LIP_EXP)

    return base + dome + lip


def leaf_bottom_z(theta, r):
    """底面：整块放在 z=0 的平面，保证底座完全平整"""
    return LEAF_BOT_Z


# ---------------- Lotus-like base (connected & curved) ----------------
def build_lotus_base(existing_V, existing_F):
    V = existing_V
    F = existing_F
    thetas = [TAU * i / N_TH for i in range(N_TH)]

    # 预计算外缘半径
    rs_top = [max(LEAF_R_INNER, leaf_radius(th)) for th in thetas]

    # 内缘（与花瓶相连的一圈）—— 放在 LEAF_ATTACH_Z 高度，避免 z=0 共面
    ringA = []
    for i, th in enumerate(thetas):
        rA = LEAF_BLEND_R
        zA = LEAF_ATTACH_Z
        xA = rA * math.cos(th)
        yA = rA * math.sin(th)
        ringA.append(len(V))
        V.append((xA, yA, zA))

    # 外缘顶面（上翘）
    ringB = []
    for i, th in enumerate(thetas):
        rB = rs_top[i]
        zB = leaf_top_z(th, rB)
        xB = rB * math.cos(th)
        yB = rB * math.sin(th)
        ringB.append(len(V))
        V.append((xB, yB, zB))

    # 顶面：ringA -> ringB（非共面，形成弧度）
    connect_rings(F, ringA, ringB, reverse=False)

    # 与花瓶底（z=0 的外底环）建立“连接带”，使二者成为一体
    outer_bottom = [i for i in range(N_TH)]  # build_vase_body 中最早的一圈
    connect_rings(F, outer_bottom, ringA, reverse=True)  # 轻微上抬后的带状连接

    # ——底面两圈（全部 z=0，做成完全平底）——
    ringA_bot = []
    ringB_bot = []
    for i, th in enumerate(thetas):
        rA = LEAF_BLEND_R
        zA = LEAF_BOT_Z  # = 0.0
        xA = rA * math.cos(th)
        yA = rA * math.sin(th)
        ringA_bot.append(len(V))
        V.append((xA, yA, zA))

    for i, th in enumerate(thetas):
        rB = rs_top[i]
        zB = LEAF_BOT_Z  # = 0.0
        xB = rB * math.cos(th)
        yB = rB * math.sin(th)
        ringB_bot.append(len(V))
        V.append((xB, yB, zB))

    # 侧壁与底面封闭
    connect_rings(F, ringA, ringA_bot, reverse=False)  # 内侧壁（上顶面到平底）
    connect_rings(F, ringB, ringB_bot, reverse=False)  # 外侧壁（上顶面到平底）
    connect_rings(F, ringA_bot, ringB_bot, reverse=True)  # 底面封底（平底大环）

    # ——把花瓶中心底盘外圈与荷叶内底相连，补齐底面中间那圈的平面——
    outer_bottom = [i for i in range(N_TH)]  # vase z=0 外圈
    connect_rings(F, outer_bottom, ringA_bot, reverse=True)  # 填平 中盘→荷叶内底 的平面

    return V, F


# ---------------- Standing arc text on (curved) base ----------------
def add_standing_text(V, F):
    segs = WORDS
    cols_per_char = 3 + COL_GAP
    total_cols = 0
    glyphs_by_seg = []
    for text, _h in segs:
        gs = [GL.get(ch, GL[" "]) for ch in text.upper()]
        glyphs_by_seg.append(gs)
        total_cols += len(gs) * cols_per_char

    start_ang = -math.radians(TEXT_ARC_SPAN_DEG) / 2.0
    arc_span = math.radians(TEXT_ARC_SPAN_DEG)

    def axes(a):
        # T: 切向，R: 径向，W: 竖直
        T = (-math.sin(a), math.cos(a), 0.0)
        R = (math.cos(a), math.sin(a), 0.0)
        W = (0.0, 0.0, 1.0)
        return T, R, W

    col_cursor = 0
    for seg_idx, (text, seg_h) in enumerate(segs):
        gs = glyphs_by_seg[seg_idx]
        for g in gs:
            for row in range(5):
                for col in range(3):
                    if g[row][col] == "X":
                        frac = (col_cursor + col + 0.5) / total_cols
                        a = start_ang + frac * arc_span
                        T, R, W = axes(a)

                        # 行偏移（3x5 点阵的行号：向外/向内轻微摆布）
                        radial_offset = (row - 2.0) * PIX_H
                        # 文字柱块中心的极坐标半径
                        r_glyph = TEXT_RING_R - radial_offset

                        # 依据荷叶顶面形状计算该角度/半径下的顶面高度，让文字贴合弧面
                        z_top_here = leaf_top_z(a, r_glyph) + TEXT_Z_CLEAR

                        cx = (r_glyph) * math.cos(a)
                        cy = (r_glyph) * math.sin(a)
                        cz = z_top_here + seg_h / 2.0

                        lu = PIX_W / 2.0
                        lv = PIX_H / 2.0
                        lw = seg_h / 2.0

                        corners = []
                        for su in (-1, 1):
                            for sv in (-1, 1):
                                for sw in (-1, 1):
                                    dx = (
                                        T[0] * lu * su + R[0] * lv * sv + W[0] * lw * sw
                                    )
                                    dy = (
                                        T[1] * lu * su + R[1] * lv * sv + W[1] * lw * sw
                                    )
                                    dz = (
                                        T[2] * lu * su + R[2] * lv * sv + W[2] * lw * sw
                                    )
                                    corners.append((cx + dx, cy + dy, cz + dz))

                        base = len(V)
                        V.extend(corners)
                        idx = [base + i for i in range(8)]

                        def quad(i0, i1, i2, i3):
                            F.append((i0, i1, i2))
                            F.append((i0, i2, i3))

                        # 六面
                        quad(idx[0], idx[1], idx[3], idx[2])  # top/bottom等面
                        quad(idx[4], idx[6], idx[7], idx[5])
                        quad(idx[0], idx[2], idx[6], idx[4])
                        quad(idx[1], idx[5], idx[7], idx[3])
                        quad(idx[0], idx[4], idx[5], idx[1])
                        quad(idx[2], idx[3], idx[7], idx[6])
            col_cursor += len(g) * cols_per_char


# ---------------- STL writer ----------------
def facet_normal(a, b, c):
    ax, ay, az = a
    bx, by, bz = b
    cx, cy, cz = c
    ux, uy, uz = bx - ax, by - ay, bz - az
    vx, vy, vz = cx - ax, cy - ay, cz - az
    nx = uy * vz - uz * vy
    ny = uz * vx - ux * vz
    nz = ux * vy - uy * vx
    L = math.sqrt(nx * nx + ny * ny + nz * nz) or 1.0
    return (nx / L, ny / L, nz / L)


def write_ascii_stl(path, V, F):
    with open(path, "w", encoding="utf-8") as f:
        f.write("solid gyroid_melody_200_lotus_twist_text\n")
        for a, b, c in F:
            nx, ny, nz = facet_normal(V[a], V[b], V[c])
            f.write(f"  facet normal {nx:.6e} {ny:.6e} {nz:.6e}\n")
            f.write("    outer loop\n")
            ax, ay, az = V[a]
            bx, by, bz = V[b]
            cx, cy, cz = V[c]
            f.write(f"      vertex {ax:.6e} {ay:.6e} {az:.6e}\n")
            f.write(f"      vertex {bx:.6e} {by:.6e} {bz:.6e}\n")
            f.write(f"      vertex {cx:.6e} {cy:.6e} {cz:.6e}\n")
            f.write("    endloop\n")
            f.write("  endfacet\n")
        f.write("endsolid gyroid_melody_200_lotus_twist_text\n")


# ---------------- Build ----------------
V, F = build_vase_body()
V, F = build_lotus_base(V, F)
add_standing_text(V, F)
write_ascii_stl(OUT_PATH, V, F)

(len(V), len(F), OUT_PATH)
