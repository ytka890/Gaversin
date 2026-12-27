def gaversin(S1,S2,D1,D2):
    dEarth = 6371 * 2
    pi = 3.141592653589793

    def sin(x) :
        x = (x + pi) % (2 * pi) - pi
        res = 0.0
        term = x
        for n in range(1, 16) :
            res += term
            term *= -x * x / ((2 * n) * (2 * n + 1))
        return res

    def arcsin(x) :
        if x >= 1 :
            return pi / 2
        if x <= -1 :
            return -pi / 2

        y = x
        for _ in range(10) :
            cos_y = sin(pi / 2 - y)
            y -= (sin(y) - x) / cos_y
        return y

    def cos(x) :
        return sin(pi / 2 - x)

    def sqrt(x) :
        return x ** 0.5

    S1 = S1 * (pi/180)
    S2 = S2 * (pi/180)
    D1 = D1 * (pi/180)
    D2 = D2 * (pi/180)
    deltaS = S2 - S1
    deltaD = D2 - D1
    a = (sin(deltaS / 2) ** 2) + (sin(deltaD / 2) ** 2) * cos(S1) * cos(S2)
    L = dEarth * arcsin(sqrt(a))
    
    return L
