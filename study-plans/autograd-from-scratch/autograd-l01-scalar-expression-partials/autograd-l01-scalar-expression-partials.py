def d(a: float, b:float, c: float)-> float:
    return a*b+c
def part(a: float, b: float, c: float, h: float, s: str) -> float:
    if s=="a":
        return (d(a+h, b, c)-d(a, b, c))/h
    elif s=="b":
        return (d(a, b+h, c)-d(a, b, c))/h
    else:
        return (d(a, b, c+h)-d(a, b, c))/h
def scalar_expression_partials(a: float, b: float, c: float, h: float) -> tuple[float, float, float, float]:
    """
    Returns the expression value and numerical partials for a, b, and c.
    """
    return (d(a, b, c), part(a,b,c,h, "a"), part(a,b,c,h, "b"), part(a,b,c,h, "c"))
    
    pass
