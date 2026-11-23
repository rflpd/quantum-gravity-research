"""Restricted arithmetic reader and RN collocation kernels; no Wolfram execution.

Input equations: Boyce and Santos, JHEP12(2025)017, published supplement.
The input bytes are never passed to Python eval/exec or a Wolfram kernel.
"""

import ast
import hashlib
import io
import re
import sys
import zipfile

import mpmath as mp
import numpy as np
from scipy.linalg import eig

SYMBOLS = {"I", "M", "Q", "mu", "omega", "y"}
HEADER = re.compile(r"^([A-Za-z0-9]+|[ab]\\\[Omega\][12](?:minus|plus))\[y_\]\s*=", re.MULTILINE)


class Arithmetic:
    """A hash-consed arithmetic AST, evaluated with explicit allowed operations."""

    def __init__(self, source):
        self.sha256 = hashlib.sha256(source.encode("ascii")).hexdigest()
        text = source.replace(r"\[Omega]0", "omega").replace(r"\[Omega]", "omega")
        text = text.replace(r"\[Mu]", "mu").replace("^", "**")
        text = text.replace("[", "(").replace("]", ")")
        text = " ".join(text.split())
        if len(text) > 2_000_000:
            raise ValueError("Expression exceeds parser ceiling")
        tree = ast.parse(text, mode="eval")
        self.nodes, indices = [], {}
        stack, resolved = [(tree.body, False)], {}
        while stack:
            node, visited = stack.pop()
            if not visited:
                stack.append((node, True))
                stack.extend((child, False) for child in ast.iter_child_nodes(node))
                continue
            if isinstance(node, ast.Constant) and type(node.value) is int:
                key = ("constant", node.value)
            elif isinstance(node, ast.Name) and node.id in SYMBOLS | {"Sqrt"}:
                key = ("name", node.id)
            elif isinstance(node, ast.BinOp) and type(node.op) in (ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow):
                if isinstance(node.op, ast.Pow):
                    if not isinstance(node.right, ast.Constant) or type(node.right.value) is not int:
                        raise ValueError("Only nonnegative integer powers are allowed")
                    if not 0 <= node.right.value <= 128:
                        raise ValueError("Power exceeds ceiling")
                    key = ("power", resolved[id(node.left)], node.right.value)
                else:
                    key = (type(node.op).__name__, resolved[id(node.left)], resolved[id(node.right)])
            elif isinstance(node, ast.UnaryOp) and type(node.op) in (ast.USub, ast.UAdd):
                key = (type(node.op).__name__, resolved[id(node.operand)])
            elif (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                  and node.func.id == "Sqrt" and len(node.args) == 1 and not node.keywords):
                key = ("sqrt", resolved[id(node.args[0])])
            elif isinstance(node, (ast.operator, ast.unaryop, ast.Load)):
                continue
            else:
                raise ValueError(f"Unsupported arithmetic syntax: {type(node).__name__}")
            if key not in indices:
                indices[key] = len(self.nodes)
                self.nodes.append(key)
            resolved[id(node)] = indices[key]
        self.root = resolved[id(tree.body)]
        if len(self.nodes) > 250_000:
            raise ValueError("Arithmetic node ceiling exceeded")
        # Sqrt is allowed as a call head only, never as a numerical variable.
        heads = {id(node.func) for node in ast.walk(tree) if isinstance(node, ast.Call)}
        for node in ast.walk(tree):
            if isinstance(node, ast.Name) and node.id == "Sqrt":
                if id(node) not in heads:
                    raise ValueError("Bare function name")

    def __call__(self, env, ctx=mp.mp):
        values = []
        for node in self.nodes:
            op, args = node[0], node[1:]
            if op == "constant":
                value = ctx.mpf(args[0])
            elif op == "name":
                value = None if args[0] == "Sqrt" else env[args[0]]
            elif op == "Add":
                value = values[args[0]] + values[args[1]]
            elif op == "Sub":
                value = values[args[0]] - values[args[1]]
            elif op == "Mult":
                value = values[args[0]] * values[args[1]]
            elif op == "Div":
                value = values[args[0]] / values[args[1]]
            elif op == "power":
                value = values[args[0]] ** args[1]
            elif op == "sqrt":
                operand = values[args[0]]
                value = np.array([ctx.sqrt(v) for v in operand], dtype=object) if isinstance(operand, np.ndarray) else ctx.sqrt(operand)
            elif op == "USub":
                value = -values[args[0]]
            else:
                value = values[args[0]]
            values.append(value)
        return values[self.root]


def read_equations(path, expected_hash, response=False, parity=None, coefficients=(4,5,6,7,8)):
    payload = path.read_bytes()
    if hashlib.sha256(payload).hexdigest() != expected_hash:
        raise ValueError("Supplement hash changed")
    sys.setrecursionlimit(max(sys.getrecursionlimit(), 20000))
    result = {}
    member = "MoncriefEFTCorrections.m" if response else "RegMoncriefCoeffs.m"
    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
        text = archive.read(member).decode("ascii").replace("\r\n", "\n")
    text = re.sub(r"\(\*.*?\*\)", "", text, flags=re.DOTALL)
    matches = list(HEADER.finditer(text))
    if len(matches) != (136 if response else 12):
        raise ValueError("Unexpected definition inventory")
    for k, match in enumerate(matches):
        name = match.group(1)
        if parity is not None and f"2{parity}" not in name:
            continue
        if response and not ("microcan2" in name or r"\[Omega]2" in name):
            continue
        if response and "microcan" in name and not name.endswith(tuple(f"c{i}" for i in coefficients)):
            continue
        end = matches[k+1].start() if k+1 < len(matches) else len(text)
        if name in result:
            raise ValueError("Duplicate equation name")
        result[name] = Arithmetic(text[match.end():end].strip())
    return result


def environment(Q, omega, y):
    return {"M": mp.mpf(1), "Q": mp.mpf(Q), "mu": mp.mpf(2),
            "omega": mp.mpc(omega), "y": y, "I": mp.j}


def sampled(expr, env, ys):
    value = expr({**env, "y": np.array(ys, dtype=object)})
    if np.ndim(value) == 0:
        return [value] * len(ys)
    return list(value)


def chebyshev(degree):
    if type(degree) is not int or degree < 2:
        raise ValueError("Expected polynomial degree >=2")
    ys = [(1-mp.cos(mp.pi*j/degree))/2 for j in range(degree+1)]
    ys[0], ys[-1] = mp.mpf(0), mp.mpf(1)
    weights = [mp.mpf((-1)**j) * (mp.mpf('0.5') if j in (0, degree) else 1)
               for j in range(degree+1)]
    D = mp.matrix(degree+1)
    for i in range(degree+1):
        for j in range(degree+1):
            if i != j:
                D[i,j] = weights[j]/weights[i]/(ys[i]-ys[j])
        D[i,i] = -mp.fsum(D[i,j] for j in range(degree+1) if j != i)
    return ys, D, D*D


def pencil(equations, parity, Q, ys, D, D2):
    env = environment(Q, 0, None)
    p = sampled(equations[f"p2{parity}"], env, ys)
    qs = [sampled(equations[f"q2{parity}"], {**env, "omega": mp.mpf(w)}, ys) for w in (0, 1, -1)]
    rs = [sampled(equations[f"r2{parity}"], {**env, "omega": mp.mpf(w)}, ys) for w in (0, 1, -1)]
    n = len(ys)
    K = [mp.matrix(n) for _ in range(3)]
    scale = [max(mp.mpf(1), abs(p[i]), *(abs(q[i]) for q in qs), *(abs(r[i]) for r in rs)) for i in range(n)]
    for i in range(n):
        q0, q1 = qs[0][i], (qs[1][i]-qs[2][i])/2
        r0, r1, r2 = rs[0][i], (rs[1][i]-rs[2][i])/2, (rs[1][i]+rs[2][i])/2-rs[0][i]
        for j in range(n):
            K[0][i,j] = (p[i]*D2[i,j]+q0*D[i,j]+(r0 if i == j else 0))/scale[i]
            K[1][i,j] = (q1*D[i,j]+(r1 if i == j else 0))/scale[i]
        K[2][i,i] = r2/scale[i]
    return K, scale


def seed_mode(K, target):
    k0,k1,k2 = [np.array(v.tolist(), dtype=complex) for v in K]
    n = len(k0)
    z, eye = np.zeros_like(k0), np.eye(n)
    A, B = np.block([[z,eye],[-k0,-k1]]), np.block([[eye,z],[z,k2]])
    w, vec = eig(A, B)
    eligible = np.flatnonzero(np.isfinite(w) & (w.real > 0) & (w.imag < 0))
    if not len(eligible):
        raise ValueError("No damped positive-frequency seed")
    index = eligible[np.argmin(abs(w[eligible]-complex(target)))]
    Y = vec[:n,index]/vec[0,index]
    return mp.mpc(complex(w[index])), mp.matrix([mp.mpc(complex(v)) for v in Y])


def norm_residual(L, Y, rhs=None):
    rhs = mp.zeros(Y.rows,1) if rhs is None else rhs
    return mp.norm(L*Y-rhs, mp.inf)/max(mp.mpf(1), mp.mnorm(L,mp.inf)*mp.norm(Y,mp.inf)+mp.norm(rhs,mp.inf))


def refine(K, omega, Y, tolerance, max_iterations):
    n = len(Y)
    for iteration in range(max_iterations+1):
        L = K[0]+omega*K[1]+omega**2*K[2]
        residual = norm_residual(L,Y)
        if residual < tolerance and abs(Y[0]-1) < tolerance:
            return omega, Y, residual, iteration
        if iteration == max_iterations:
            raise ValueError(f"Newton failed: residual {residual}")
        derivative = (K[1]+2*omega*K[2])*Y
        J = mp.matrix(n+1)
        J[:n,:n] = L
        J[:n,n] = derivative
        J[n,0] = 1
        rhs = mp.matrix(list(-L*Y)+[1-Y[0]])
        step = mp.lu_solve(J,rhs)
        Y += step[:n,0]
        omega += step[n]
    raise AssertionError("Unreachable")


def interpolated(ys, values, points):
    n = len(ys)-1
    coeff = []
    for k in range(n+1):
        ck = 2*mp.fsum(values[j]*mp.cos(mp.pi*j*k/n)*(mp.mpf('0.5') if j in (0,n) else 1)
                       for j in range(n+1))/n
        coeff.append(ck*(mp.mpf('0.5') if k in (0,n) else 1))
    output = []
    for y in points:
        x = 1-2*y
        t0,t1,d0,d1,s0,s1 = mp.mpf(1),x,mp.mpf(0),mp.mpf(-2),mp.mpf(0),mp.mpf(0)
        value,first,second = coeff[0]+coeff[1]*x,-2*coeff[1],mp.mpc(0)
        for k in range(2,n+1):
            t,d,s = 2*x*t1-t0, -4*t1+2*x*d1-d0, -8*d1+2*x*s1-s0
            value,first,second = value+coeff[k]*t,first+coeff[k]*d,second+coeff[k]*s
            t0,t1,d0,d1,s0,s1 = t1,t,d1,d,s1,s
        output.append((value,first,second))
    return output


def offgrid_residual(equations, parity, Q, omega, ys, Y):
    points = [(a+b)/2 for a,b in zip(ys[:-1],ys[1:])]
    vals = interpolated(ys,Y,points)
    env = environment(Q,omega,None)
    p,q,r = [sampled(equations[f"{key}2{parity}"],env,points) for key in "pqr"]
    return max(abs(p[i]*s+q[i]*d+r[i]*v)/max(mp.mpf(1),abs(p[i]*s)+abs(q[i]*d)+abs(r[i]*v))
               for i,(v,d,s) in enumerate(vals))


def axial_identity(equations, Q, omega):
    Q, M, omega = mp.mpf(Q),mp.mpf(1),mp.mpc(omega)
    rp,rm = 1+mp.sqrt(1-Q**2),1-mp.sqrt(1-Q**2)
    kappa = (rp-rm)/(2*rp**2)
    errors = []
    for y in map(mp.mpf, ('0.17','0.43','0.81')):
        r = rp/(1-y)
        alpha = rm/rp
        f = y*(1-alpha+alpha*y)
        a = (1-y)**2/rp
        C = f*a
        Cp = (1-alpha+2*alpha*y)*a-2*f*(1-y)/rp
        Bp = -mp.j*omega/(2*kappa*y)+2*M*mp.j*omega/(1-y)+mp.j*omega*rp/(1-y)**2
        Bpp = mp.j*omega/(2*kappa*y**2)+2*M*mp.j*omega/(1-y)**2+2*mp.j*omega*rp/(1-y)**3
        V = 6/r**2-(3+mp.sqrt(9+16*Q**2))/r**3+4*Q**2/r**4
        P,T,U = C**2, C*Cp+2*C**2*Bp, C**2*(Bpp+Bp**2)+C*Cp*Bp+omega**2-f*V
        env = environment(Q,omega,y)
        p,q,s = [equations[f"{key}2minus"](env) for key in 'pqr']
        errors.extend([abs(q/p-T/P)/max(1,abs(T/P)),abs(s/p-U/P)/max(1,abs(U/P))])
    return max(errors)


def frequency_identity(equations, corrections, parity, Q, omega):
    errors = []
    for y in map(mp.mpf, ('0','0.17','0.43','0.81','1')):
        env = environment(Q,omega,y)
        for raw,key in (("r","a"),("q","b")):
            derivative = (equations[f"{raw}2{parity}"]({**env,"omega":omega+1})
                          -equations[f"{raw}2{parity}"]({**env,"omega":omega-1}))/2
            value = corrections[rf"{key}\[Omega]2{parity}"](env)
            errors.append(abs(value+derivative)/max(1,abs(value),abs(derivative)))
    return max(errors)
