# interpreter.py

class Scope:
    def __init__(s,p=None):
        s.p=p; s.v={}
    def get(s,k):
        if k in s.v: return s.v[k]
        if s.p: return s.p.get(k)
        raise Exception(f"Undefined {k}")
    def set(s,k,v): s.v[k]=v

class Return(Exception):
    def __init__(s,v): s.v=v

class Fn:
    def __init__(s,n,p,b,env):
        s.n=n; s.p=p; s.b=b; s.env=env

class I:
    def __init__(s): s.g=Scope()

    def v(s,n,e=None):
        e=e or s.g
        return getattr(s,f"v_{type(n).__name__}")(n,e)

    def v_Program(s,n,e):
        r=None
        for x in n.ss: r=s.v(x,e)
        return r

    def v_Block(s,n,e):
        ne=Scope(e)
        r=None
        for x in n.ss: r=s.v(x,ne)
        return r

    def v_Num(s,n,e): return n.t.value
    def v_Str(s,n,e): return n.t.value
    def v_Var(s,n,e): return e.get(n.n)

    def v_Assign(s,n,e):
        v=s.v(n.v,e); e.set(n.n,v); return v

    def v_BinOp(s,n,e):
        l=s.v(n.l,e); r=s.v(n.r,e)
        return {
            "PLUS":l+r,"MINUS":l-r,"STAR":l*r,"SLASH":l/r,
            "GT":l>r,"LT":l<r,"EQEQ":l==r
        }[n.o.type]

    def v_If(s,n,e):
        if s.v(n.c,e): return s.v(n.t,e)
        if n.e: return s.v(n.e,e)

    def v_While(s,n,e):
        while s.v(n.c,e): s.v(n.b,e)

    def v_FnDef(s,n,e):
        e.set(n.n,Fn(n.n,n.p,n.b,e))

    def v_FnCall(s,n,e):
        fn=e.get(n.n)
        ne=Scope(fn.env)
        for p,a in zip(fn.p,n.a):
            ne.set(p,s.v(a,e))
        try:
            return s.v(fn.b,ne)
        except Return as r:
            return r.v

    def v_Ret(s,n,e): raise Return(s.v(n.v,e))

    def v_DictNode(s,n,e):
        return {s.v(k,e):s.v(v,e) for k,v in n.p.items()}

    def v_Index(s,n,e):
        return s.v(n.o,e)[s.v(n.k,e)]
