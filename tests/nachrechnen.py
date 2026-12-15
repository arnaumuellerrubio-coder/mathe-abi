#!/usr/bin/env python3
"""
Rechnet die Ergebnisse der Themenblöcke unabhängig nach.

In den Markdown-Dateien steht bei jedem Ergebnis eine unsichtbare
Kontrollzeile, z. B.

    <!-- pruefen: P_D(B) = 15/29 -->
    <!-- pruefen: P(M) = 0,315 -->
    <!-- pruefen: unabhängig = nein -->

Dieses Skript rechnet jede Aufgabe mit exakten Brüchen aus den
Angaben der Aufgabe neu (Funktionen unten) und vergleicht:

  * Bruch (15/29)         -> muss exakt stimmen
  * Dezimalzahl (0,4667)  -> muss auf so viele Stellen gerundet stimmen
  * ja / nein             -> Wahrheitswert

Außerdem wird geprüft, ob der Kontrollwert auch sichtbar im Ergebnis
steht (z. B. 0{,}315 oder \\frac{15}{29}), und ob jede Aufgabe Hinweis,
Lösungsweg, Ergebnis, Schwierigkeit und mindestens eine Kontrollzeile hat.

Aufruf:  python3 tests/nachrechnen.py
"""
import re
import sys
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction as F
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
INHALTE = WURZEL / "inhalte"


# --------------------------------------------------------------------------
# Unabhängige Rechnungen – eine Funktion pro Themenblock.
# Ausgangspunkt sind immer die Zahlen aus der Aufgabenstellung, nicht die
# Zwischenergebnisse aus dem Lösungsweg.
# --------------------------------------------------------------------------

def bedingte_wahrscheinlichkeit():
    r = {}

    # Beispiel: medizinischer Test
    pK, pT_K, pTq_Kq = F("0.02"), F("0.95"), F("0.9")
    pKT = pK * pT_K
    pKqT = (1 - pK) * (1 - pTq_Kq)
    pT = pKT + pKqT
    pKTq = pK * (1 - pT_K)
    pKqTq = (1 - pK) * pTq_Kq
    r["beispiel"] = {
        "P(T)": pT,
        "P_T(K)": pKT / pT,
        "P_Tq(K)": pKTq / (1 - pT),
        "P_Tq(Kq)": pKqTq / (1 - pT),
    }

    # 1 Vierfeldertafel ergänzen
    pB, pS, pBS = F("0.4"), F("0.55"), F("0.25")
    r["vft-ergaenzen"] = {
        "P(B∩Sq)": pB - pBS,
        "P(Bq∩S)": pS - pBS,
        "P(Bq∩Sq)": 1 - pB - pS + pBS,
        "P(Bq)": 1 - pB,
        "P(Sq)": 1 - pS,
    }

    # 2 Bedingte Wahrscheinlichkeiten aus einer Tabelle (absolute Häufigkeiten)
    n, nU, nS, nUS = 400, 160, 150, 48
    r["tabelle-bedingt"] = {
        "P_U(S)": F(nUS, nU),
        "P_S(U)": F(nUS, nS),
        "P_Uq(S)": F(nS - nUS, n - nU),
    }

    # 3 Zwei Werke
    pA, pD_A, pD_B = F("0.7"), F("0.02"), F("0.05")
    pBD = (1 - pA) * pD_B
    pD = pA * pD_A + pBD
    r["zwei-werke"] = {"P(B∩D)": pBD, "P(D)": pD, "P_D(B)": pBD / pD}

    # 4 Umgekehrter Baum
    pA, pB_A, pB_Aq = F("0.6"), F("0.3"), F("0.5")
    pAB = pA * pB_A
    pABq = pA * (1 - pB_A)
    pB = pAB + (1 - pA) * pB_Aq
    r["baum-umkehren"] = {"P(B)": pB, "P_B(A)": pAB / pB, "P_Bq(A)": pABq / (1 - pB)}

    # 5 Unabhängigkeit
    aS, aW, aSW = F("0.3"), F("0.4"), F("0.12")
    bS, bW, bSW = F("0.5"), F("0.2"), F("0.15")
    r["unabhaengigkeit"] = {
        "a P(S)·P(W)": aS * aW,
        "a unabhängig": aS * aW == aSW,
        "b P(S)·P(W)": bS * bW,
        "b unabhängig": bS * bW == bSW,
        "b P_S(W)": bSW / bS,
    }

    # 6 Spamfilter
    pS, pM_S, pM_Sq, ziel = F("0.3"), F("0.98"), F("0.03"), F("0.99")
    pSM = pS * pM_S
    pM = pSM + (1 - pS) * pM_Sq
    pSMq = pS * (1 - pM_S)
    # d) pSM / (pSM + (1-pS) q) >= ziel  <=>  q <= pSM (1 - ziel) / (ziel (1 - pS))
    q_max = pSM * (1 - ziel) / (ziel * (1 - pS))
    r["spamfilter"] = {"P(M)": pM, "P_M(S)": pSM / pM, "P_Mq(S)": pSMq / (1 - pM), "q_max": q_max}

    # 7 Vierfeldertafel mit Parameter
    pF, pJ_F, pJ = F("0.35"), F("0.6"), F("0.45")
    pFJ = pF * pJ_F
    pFqJ = pJ - pFJ
    pFqJq = (1 - pF) - pFqJ
    pJ_Fq = pFqJ / (1 - pF)
    # d) P_J(F) = 1/2  <=>  p * pJ_F = (1 - p) * pJ_Fq
    p = pJ_Fq / (pJ_F + pJ_Fq)
    r["parameter"] = {
        "P(F∩J)": pFJ,
        "P(Fq∩J)": pFqJ,
        "P(Fq∩Jq)": pFqJq,
        "P_J(F)": pFJ / pJ,
        "P(F)·P(J)": pF * pJ,
        "unabhängig": pFJ == pF * pJ,
        "p": p,
    }
    return r


# ---- Hilfen für Polynome: Koeffizientenliste [a0, a1, a2, ...] mit Brüchen

def poly(*koeff):
    """poly(1, 9, -6, 1) = 1 + 9x - 6x^2 + x^3"""
    return [F(k) for k in koeff]


def wert(p, x):
    return sum(k * F(x) ** i for i, k in enumerate(p))


def abl(p):
    return [i * k for i, k in enumerate(p)][1:] or [F(0)]


def mal(p, q):
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def nullstellen(p, suchbereich=range(-60, 61), nenner=(1, 2, 3, 4)):
    """Rationale Nullstellen durch Probieren (reicht für Schulaufgaben)."""
    return sorted({F(z, n) for n in nenner for z in suchbereich if wert(p, F(z, n)) == 0})


def extrema(p):
    """Klassifiziert per Vorzeichenwechsel von f' (nicht per f''):
    -> Liste (x, 'H' | 'T' | 'S', f(x))"""
    d = abl(p)
    r = []
    for x in nullstellen(d):
        eps = F(1, 1000)
        links, rechts = wert(d, x - eps), wert(d, x + eps)
        art = "H" if links > 0 > rechts else "T" if links < 0 < rechts else "S"
        r.append((x, art, wert(p, x)))
    return r


def monotonie_extrempunkte():
    r = {}

    def punkte(p):
        e = extrema(p)
        return {art: [(x, y) for x, a, y in e if a == art] for art in "HTS"}

    # Beispiel
    e = punkte(poly(1, 9, -6, 1))
    (xh, yh), = e["H"]
    (xt, yt), = e["T"]
    r["beispiel"] = {"x_H": xh, "y_H": yh, "x_T": xt, "y_T": yt}

    # 1 Parabel
    (xt, yt), = punkte(poly(3, -8, 2))["T"]
    r["parabel"] = {"x_T": xt, "y_T": yt}

    # 2 Graph von f' ablesen: f' = 0,5(x+2)(x-1)(x-3). Extrema von f = Nullstellen
    # von f' mit VZW; dazu f' als "Ableitung" einer Stammfunktion klassifizieren.
    fs = mal(mal(poly(F(1, 2)), poly(2, 1)), mal(poly(-1, 1), poly(-3, 1)))
    stamm = [F(0)] + [k / (i + 1) for i, k in enumerate(fs)]
    e = punkte(stamm)
    r["graph-ableitung"] = {"x_T1": e["T"][0][0], "x_H": e["H"][0][0], "x_T2": e["T"][1][0]}

    # 3 f = -x^3 + 3x
    e = punkte(poly(0, 3, 0, -1))
    (xt, yt), = e["T"]
    (xh, yh), = e["H"]
    r["dritter-grad"] = {"x_T": xt, "y_T": yt, "x_H": xh, "y_H": yh}

    # 4 f = x^4 - 2x^2
    e = punkte(poly(0, 0, -2, 0, 1))
    assert e["T"][0][1] == e["T"][1][1]
    r["vierter-grad"] = {"x_T1": e["T"][0][0], "x_T2": e["T"][1][0], "y_T": e["T"][0][1],
                         "x_H": e["H"][0][0], "y_H": e["H"][0][1]}

    # 5 Sattelpunkt / Tiefpunkt mit f''(1) = 0
    f = poly(0, 3, -3, 1)
    g = poly(0, -4, 6, -4, 1)
    assert wert(abl(abl(f)), 1) == 0 and wert(abl(abl(g)), 1) == 0
    ef, eg = punkte(f), punkte(g)
    r["sattelpunkt"] = {"f_extrem": bool(ef["H"] or ef["T"]), "f(1)": wert(f, 1),
                        "g_extrem": bool(eg["H"] or eg["T"]), "g(1)": wert(g, 1)}

    # 6 Freizeitpark B(t) = -10t^3 + 90t^2 auf [0; 9]: globales Maximum inkl. Rand
    B = poly(0, 0, 90, -10)
    kandidaten = [F(0), F(9)] + [x for x, a, y in extrema(B) if 0 <= x <= 9]
    tmax = max(kandidaten, key=lambda x: wert(B, x))
    # stärkste Zunahme: Maximum von B' auf [0; 9]
    dB = abl(B)
    kand2 = [F(0), F(9)] + [x for x, a, y in extrema(dB) if 0 <= x <= 9]
    tz = max(kand2, key=lambda x: wert(dB, x))
    r["freizeitpark"] = {"t_max": tmax, "B_max": wert(B, tmax), "B(9)": wert(B, 9),
                         "t_zunahme": tz, "B'(3)": wert(dB, tz)}

    # 7 Schar f_a = x^3 - 3a^2 x: a aus 2a^3 = 16 durch Probieren
    a = next(F(z, n) for n in (1, 2) for z in range(1, 50) if punkte(poly(0, -3 * F(z, n) ** 2, 0, 1))["H"][0][1] == 16)
    e = punkte(poly(0, -3 * a ** 2, 0, 1))
    ortskurve = all(
        (lambda t: t[1] == -2 * t[0] ** 3)(punkte(poly(0, -3 * F(b, 3) ** 2, 0, 1))["T"][0])
        for b in range(1, 20))
    r["schar"] = {"a": a, "x_H": e["H"][0][0], "y_H": e["H"][0][1], "y_T": e["T"][0][1],
                  "ortskurve": ortskurve}
    return r


def stamm(p, c=0):
    """Stammfunktion eines Polynoms (Koeffizientenliste) mit Konstante c.
    Wird zur Sicherheit durch Ableiten bestätigt."""
    S = [F(c)] + [k / (i + 1) for i, k in enumerate(p)]
    assert abl(S)[:len(p)] == p
    return S


def stammfunktionen():
    r = {}
    k = lambda P, n: P[n] if n < len(P) else F(0)

    # Beispiel: f = x^2 - 1, F(3) = 7
    G = stamm(poly(-1, 0, 1))
    r["beispiel"] = {"C": 7 - wert(G, 3)}

    # 1 Potenzregel
    A, B, Cc = stamm(poly(0, 0, 6)), stamm(poly(0, 0, 0, 0, 1)), stamm(poly(5, -6, 0, 4))
    r["potenzregel"] = {"a_x3": k(A, 3), "b_x5": k(B, 5), "c_x4": k(Cc, 4), "c_x2": k(Cc, 2), "c_x1": k(Cc, 1)}

    # 2 Probe durch Ableiten (Vergleich der Ableitung mit f, nicht mit einer Stammfunktion)
    f = poly(0, -4, 3)
    kandidaten = {"F1": poly(7, 0, -2, 1), "F2": poly(0, 0, -4, 1), "F3": poly(-1, 0, -2, 1), "F4": poly(-4, 6)}
    gleich = lambda p, q: all(k(p, i) == k(q, i) for i in range(max(len(p), len(q))))
    r["probe"] = {n: gleich(abl(P), f) for n, P in kandidaten.items()}

    # 3 Potenzen k*x^n mit rationalem n: Stammfunktion (k/(n+1)) x^(n+1),
    # Kontrolle durch Ableiten: (k/(n+1)) * (n+1) * x^n
    def potenz(koeff, n):
        n, koeff = F(n), F(koeff)
        a, m = koeff / (n + 1), n + 1
        assert a * m == koeff and m - 1 == n
        return a, m
    _, ea = potenz(1, -2)
    kb, eb = potenz(1, F(1, 2))
    kc, ec = potenz(3, -4)
    assert kc == -1
    r["potenzen"] = {"a_exp": ea, "b_koeff": kb, "b_exp": eb, "c_exp": ec}

    # 4 erst umformen: Produkte ausmultiplizieren, Quotient Koeffizient für Koeffizient teilen
    a = stamm(mal(poly(2, 1), poly(2, 1)))
    zaehler = poly(0, -2, 0, 1)                   # x^3 - 2x
    assert zaehler[0] == 0                        # durch x teilbar
    b = stamm(zaehler[1:])                        # geteilt durch x: Koeffizienten rücken eins nach unten
    c = stamm(mal(poly(0, 1), mal(poly(-1, 1), poly(1, 1))))
    r["vereinfachen"] = {"a_x3": k(a, 3), "a_x2": k(a, 2), "a_x1": k(a, 1),
                         "b_x3": k(b, 3), "b_x1": k(b, 1), "c_x4": k(c, 4), "c_x2": k(c, 2)}

    # 5 durch einen Punkt
    f = poly(1, -2, 3)
    G = stamm(f)
    C = 4 - wert(G, 1)
    Fp = stamm(f, C)
    diskriminante = f[1] ** 2 - 4 * f[2] * f[0]
    r["punkt"] = {"C": C, "F(2)": wert(Fp, 2), "extremstellen": diskriminante >= 0}

    # 6 Graph von f -> F
    f = poly(-2, 0, F(1, 2))
    G = stamm(f)
    e = extrema(G)
    (xh,) = [x for x, art, _ in e if art == "H"]
    (xt,) = [x for x, art, _ in e if art == "T"]
    (xw,) = [x for x, art, _ in extrema(f)]       # Wendestelle von F = Extremstelle von f
    r["graph-stammfunktion"] = {"x_H": xh, "x_T": xt, "x_W": xw, "koeff_x3": k(G, 3)}

    # 7 Becken: V' = r, V(0) = 10
    rate = poly(0, 3, F(-1, 2))
    V = stamm(rate, 10)
    r["becken"] = {"V_t3": k(V, 3), "V_t2": k(V, 2), "V(6)": wert(V, 6), "zufluss": wert(V, 4) - wert(V, 2)}
    return r


def integral(p, a, b):
    """Bestimmtes Integral eines Polynoms, exakt über die Stammfunktion."""
    S = stamm(p)
    return wert(S, b) - wert(S, a)


def integral_numerisch(f, a, b, n=2000):
    """Simpson-Regel als zweite, unabhängige Kontrolle (Gleitkomma)."""
    a, b = float(a), float(b)
    h = (b - a) / n
    s = f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n))
    return s * h / 3


def nah(exakt, numerisch, eps=1e-6):
    assert abs(float(exakt) - numerisch) < eps, (exakt, numerisch)
    return exakt


def wurzel_exakt(x, exp):
    """x^exp für rationale exp, nur wenn das Ergebnis rational ist (z. B. 4^(3/2) = 8)."""
    x, exp = F(x), F(exp)
    def wurzel(q, n):
        for z in (q.numerator, q.denominator):
            r = round(abs(z) ** (1 / n))
            if r ** n != abs(z):
                raise ValueError("nicht rational")
        return F(round(q.numerator ** (1 / n)), round(q.denominator ** (1 / n)))
    return wurzel(x, exp.denominator) ** exp.numerator


def bestimmtes_integral():
    r = {}
    poly_f = lambda p: (lambda x: sum(float(k) * x ** i for i, k in enumerate(p)))
    prf = lambda p, a, b: nah(integral(p, a, b), integral_numerisch(poly_f(p), a, b))

    r["beispiel"] = {"integral": prf(poly(2, -2, 1), 1, 3)}
    r["hauptsatz"] = {"a": prf(poly(0, 0, 3), 0, 2), "b": prf(poly(1, 2), 1, 4), "c": prf(poly(0, -1, 0, 1), -1, 2)}

    # Gerade: Dreiecke (Geometrie) und Hauptsatz müssen übereinstimmen
    dreiecke = -F(1, 2) * 1 * 1 + F(1, 2) * 2 * 2
    assert dreiecke == integral(poly(-1, 1), 0, 3)
    b = next(F(z, 4) for z in range(1, 100) if integral(poly(-1, 1), 0, F(z, 4)) == 0)
    r["gerade"] = {"integral": dreiecke, "b": b}

    # Rechenregeln, zusätzlich an einem konkreten Beispielpaar f, g getestet
    I_f02, I_f25, I_g02 = F(5), F(-3), F(4)
    r["rechenregeln"] = {"a": I_f02 + I_f25, "b": -I_f02, "c": 2 * I_f02 - 3 * I_g02, "d": F(0)}
    pf, pg = poly(1, -2, 3), poly(4, 0, -1)
    assert integral(pf, 0, 2) + integral(pf, 2, 5) == integral(pf, 0, 5)
    assert integral(pf, 2, 0) == -integral(pf, 0, 2)
    assert integral([2 * u - 3 * v for u, v in zip(pf, pg)], 0, 2) == 2 * integral(pf, 0, 2) - 3 * integral(pg, 0, 2)

    # Symmetrie: direkt über [-a; a] gerechnet, nicht mit der Symmetrieregel
    r["symmetrie"] = {"a": prf(poly(0, -4, 0, 1), -2, 2), "b": prf(poly(1, 0, 1), -3, 3),
                      "c": prf(poly(0, 0, 3, 0, 0, 1), -1, 1)}

    # Potenzen mit rationalem Exponenten: Stammfunktion x^(n+1)/(n+1)
    def pot_int(terme, a, b):   # terme: [(koeff, exponent)]
        S = lambda x: sum(F(k) / (F(n) + 1) * wurzel_exakt(x, F(n) + 1) for k, n in terme)
        exakt = S(b) - S(a)
        return nah(exakt, integral_numerisch(lambda x: sum(float(k) * x ** float(n) for k, n in terme), a, b))
    r["potenzen"] = {"a": pot_int([(1, F(1, 2))], 1, 4), "b": pot_int([(1, -2)], 1, 2),
                     "c": pot_int([(1, 0), (1, -2)], 1, 3)}

    # Parameter: durch Probieren über ein Raster von Brüchen
    kand = [F(z, n) for n in range(1, 13) for z in range(1, 200)]
    k = min(x for x in kand if integral(poly(0, 0, 1), 0, x) == 9)
    a = next(x for x in sorted(set(kand) | {-x for x in kand}) if integral(poly(0, -1, x), 0, 2) == 4)
    bb = min(x for x in kand if x > 1 and integral(poly(0, 2), 1, x) == 8)
    r["parameter"] = {"k": k, "a": a, "b": bb}

    # Integralfunktion I(x) = ∫_0^x (t^2 - 4t + 3) dt
    f = poly(3, -4, 1)
    I = stamm(f)
    e = extrema(I)
    (xh, _, yh), = [t for t in e if t[1] == "H"]
    (xt, _, yt), = [t for t in e if t[1] == "T"]
    r["integralfunktion"] = {"x_H": xh, "y_H": yh, "x_T": xt, "y_T": yt,
                             "A_01": prf(f, 0, 1), "A_13": prf(f, 1, 3)}
    return r


class Knickfunktion:
    """Stückweise lineare Funktion aus Eckpunkten [(t, wert), ...]; Sprünge als doppelte t."""
    def __init__(self, ecken):
        self.e = [(F(t), F(v)) for t, v in ecken]

    def integral(self, a, b):
        """Exakt: Integral jedes linearen Stücks über die Mittelwertformel (Trapez)."""
        a, b, summe = F(a), F(b), F(0)
        for (t0, v0), (t1, v1) in zip(self.e, self.e[1:]):
            lo, hi = max(a, t0), min(b, t1)
            if hi <= lo:
                continue
            w = lambda t: v0 + (v1 - v0) * (t - t0) / (t1 - t0)
            summe += (w(lo) + w(hi)) / 2 * (hi - lo)
        return summe


def bestand_flaeche():
    r = {}
    rast = [F(z, 8) for z in range(0, 8 * 40 + 1)]   # Zeitraster in Achtel-Schritten

    v = Knickfunktion([(0, 0), (10, 6), (30, 6), (40, 0)])
    r["beispiel"] = {"s": v.integral(0, 40)}

    z = Knickfunktion([(0, 20), (5, 20), (5, -10), (100, -10)])
    V = lambda t: 100 + z.integral(0, t)
    r["zulauf-ablauf"] = {"V(5)": V(5), "V(8)": V(8), "t": next(t for t in rast if t > 5 and V(t) == 100)}

    v = Knickfunktion([(0, 0), (4, 20), (10, 20), (15, 0)])
    r["weg"] = {"s": v.integral(0, 15), "v_mittel": v.integral(0, 15) / 15}

    q = Knickfunktion([(0, 4), (2, 0), (6, -2), (8, -2)])
    V = lambda t: 10 + q.integral(0, t)
    tmax = max((t for t in rast if t <= 8), key=V)
    r["bilanz"] = {"t_max": tmax, "V_max": V(tmax), "V(8)": V(8),
                   "t_wieder": next(t for t in rast if 0 < t <= 8 and V(t) == 10)}

    # Ober-/Untersumme direkt als Summe
    f = lambda x: F(x) ** 2
    h = F(2, 4)
    U = sum(h * f(i * h) for i in range(0, 4))
    O = sum(h * f(i * h) for i in range(1, 5))
    exakt = integral(poly(0, 0, 1), 0, 2)
    r["streifen"] = {"U4": U, "O4": O, "zwischen": U <= exakt <= O}

    # kleinstes n mit O_n - U_n < 0,1 – O_n und U_n wirklich als Summen gebildet
    def diff(n):
        h = F(2, n)
        return sum(h * f(i * h) for i in range(1, n + 1)) - sum(h * f(i * h) for i in range(0, n))
    r["genauigkeit"] = {"n": next(n for n in range(1, 1000) if diff(n) < F(1, 10))}

    # Teich: Netto-Rate 3 - 0,5t, Anfang 20
    netto = poly(3, F(-1, 2))
    V = lambda t: 20 + integral(netto, 0, t)
    tmax = max((t for t in rast if t <= 10), key=V)
    r["zwei-raten"] = {"t_max": tmax, "V_max": V(tmax), "V(10)": V(10),
                       "wieder_20": any(V(t) == 20 for t in rast if 0 < t <= 10)}
    return r


def flaeche(p, a, b):
    """Flächeninhalt zwischen Polynom p und x-Achse über [a; b]:
    an allen rationalen Nullstellen im Inneren aufteilen, Beträge addieren.
    Zur Kontrolle numerisch mit |p| (Simpson, fein)."""
    a, b = F(a), F(b)
    stellen = [a] + [x for x in nullstellen(p, range(-200, 201), (1, 2, 3, 4, 6)) if a < x < b] + [b]
    exakt = sum(abs(integral(p, u, v)) for u, v in zip(stellen, stellen[1:]))
    pf = lambda x: abs(sum(float(k) * x ** i for i, k in enumerate(p)))
    return nah(exakt, integral_numerisch(pf, a, b, 20000), 1e-4)


def minus(p, q):
    n = max(len(p), len(q))
    p, q = p + [F(0)] * (n - len(p)), q + [F(0)] * (n - len(q))
    return [u - v for u, v in zip(p, q)]


def flaechen():
    r = {}
    f = poly(0, -2, 1)
    r["beispiel"] = {"integral": integral(f, 0, 3), "A": flaeche(f, 0, 3)}

    f = poly(4, 0, -1)
    n = nullstellen(f)
    r["parabel"] = {"A": flaeche(f, n[0], n[-1])}

    f = poly(-1, 0, 1)
    r["kreuzt"] = {"integral": integral(f, 0, 2), "A": flaeche(f, 0, 2)}

    d = minus(poly(0, 0, 1), poly(2, 1))
    s = nullstellen(d)
    r["parabel-gerade"] = {"x1": s[0], "x2": s[1], "A": flaeche(d, s[0], s[-1])}

    d = minus(poly(0, 0, 0, 1), poly(0, 1))
    s = nullstellen(d)
    r["drei-schnitte"] = {"integral": integral(d, -1, 1), "A": flaeche(d, s[0], s[-1])}

    A = lambda a: flaeche(poly(0, a, -1), 0, a)
    assert all(A(F(a)) == F(a) ** 3 / 6 for a in (1, 2, 5))      # Formel aus a) an Beispielen
    r["parameter"] = {"A(3)": A(3), "a": next(F(a) for a in range(1, 100) if A(a) == 36)}

    d = minus(poly(0, 0, -2, 1), poly(0, -2, 1))
    s = nullstellen(d)
    r["wer-oben"] = {"f_oben_01": wert(d, F(1, 2)) > 0, "f_oben_12": wert(d, F(3, 2)) > 0,
                     "A": flaeche(d, s[0], s[-1])}

    f = poly(0, 0, 1)
    m = wert(abl(f), 1)
    b = wert(f, 1) - m * 1
    r["tangente"] = {"m": m, "b": b, "A": flaeche(minus(f, poly(b, m)), 0, 1)}
    return r


def maximum_auf(p, a, b):
    """(Stelle, Wert) des globalen Maximums eines Polynoms auf [a; b] – Ränder eingeschlossen."""
    kand = [F(a), F(b)] + [x for x, art, _ in extrema(p) if a <= x <= b]
    x = max(kand, key=lambda t: wert(p, t))
    return x, wert(p, x)


def integral_anwendungen():
    r = {}
    P = poly(0, F(6, 5), F(-1, 10))
    E = integral(P, 0, 12)
    r["beispiel"] = {"E": E, "P_mittel": E / 12, "P_max": maximum_auf(P, 0, 12)[1]}

    w = poly(0, F(3, 5), F(-3, 100))
    r["sonnenblume"] = {"zuwachs_10": integral(w, 0, 10), "hoehe_20": 10 + integral(w, 0, 20)}

    T = poly(10, 3, F(-1, 4))
    tm, Tm = maximum_auf(T, 0, 12)
    r["temperatur"] = {"T_max": Tm, "t_max": tm, "T_mittel": integral(T, 0, 12) / 12}

    v = poly(20, -4)
    (ts,) = nullstellen(v)
    r["bremsweg"] = {"t_stopp": ts, "bremsweg": integral(v, 0, ts), "anhalteweg": 20 * 1 + integral(v, 0, ts)}

    h = poly(4, -3, F(1, 2))
    n = [x for x in nullstellen(h) if 0 <= x <= 6]
    assert wert(h, (n[0] + n[1]) / 2) < 0          # dazwischen negativ
    r["stausee"] = {"aenderung": integral(h, 0, 6), "sinkt_ab": n[0], "sinkt_bis": n[1],
                    "absenkung": -integral(h, n[0], n[1])}

    f = poly(4, 0, F(-1, 4))
    n = nullstellen(f)
    A = integral(f, n[0], n[-1])
    r["tunnel"] = {"A": A, "V": A * 500, "f(1,5)": wert(f, F(3, 2)), "passt": wert(f, F(3, 2)) >= F(7, 2)}

    basis = poly(0, 6, -1)                         # t(6 - t)
    a = F(180) / integral(basis, 0, 6)
    ra = [a * k for k in basis]
    r["anpassen"] = {"a": a, "r_max": maximum_auf(ra, 0, 6)[1], "r_mittel": integral(ra, 0, 6) / 6}
    return r


def abl_num(f, x, h=1e-5):
    """Ableitung numerisch (zentraler Differenzenquotient, Richardson-verbessert)."""
    x = float(x)
    d1 = (f(x + h) - f(x - h)) / (2 * h)
    d2 = (f(x + 2 * h) - f(x - 2 * h)) / (4 * h)
    return (4 * d1 - d2) / 3


def pruefe_abl(exakt, f, x):
    """Der exakte (von Hand hergeleitete) Wert muss mit der numerischen Ableitung übereinstimmen."""
    return nah(F(exakt), abl_num(f, x), 1e-6)


def produkt_kettenregel():
    from math import sqrt
    r = {}
    f = lambda x: x * (2 * x - 1) ** 3
    r["beispiel"] = {"f'(1)": pruefe_abl(7, f, 1)}

    r["kette"] = {"f'(0)": pruefe_abl(12 * 2 ** 3, lambda x: (3 * x + 2) ** 4, 0),
                  "g'(4)": pruefe_abl(F(1, 3), lambda x: sqrt(2 * x + 1), 4),
                  "h'(1)": pruefe_abl(F(-2, 4), lambda x: 1 / (x * x + 1), 1)}

    fp = mal(poly(1, 0, 1), poly(-2, 3))           # exakt über Polynom-Multiplikation
    r["produkt"] = {"f'(1)": pruefe_abl(wert(abl(fp), 1), lambda x: (x * x + 1) * (3 * x - 2), 1),
                    "g'(4)": pruefe_abl(2, lambda x: sqrt(x) * (x - 4), 4)}

    q = lambda x: (2 * x + 1) / (x - 1)
    r["quotient"] = {"f'(2)": pruefe_abl(-3, q, 2),
                     "g'(1)": pruefe_abl(F(3, 4), lambda x: x * x / (x + 1), 1),
                     # f'(x) = -3/(x-1)^2: an vielen Stellen numerisch ≠ 0
                     "waagrecht": any(abs(abl_num(q, x)) < 1e-9 for x in [k / 7 for k in range(-70, 70)] if abs(x - 1) > 0.05)}

    # x(x-2)^3 als Polynom: exakte Extrema per Vorzeichenwechsel
    p = mal(poly(0, 1), mal(poly(-2, 1), mal(poly(-2, 1), poly(-2, 1))))
    e = extrema(p)
    (xt, _, yt), = [t for t in e if t[1] == "T"]
    (xs, _, _), = [t for t in e if t[1] == "S"]
    r["extrema"] = {"x_T": xt, "y_T": yt, "x_S": xs}

    g = lambda x: sqrt(x * x + 9)
    m = pruefe_abl(F(4, 5), g, 4)
    r["tangente"] = {"m": m, "b": F(5) - m * 4}

    c = lambda t: 10 * t / (t * t + 4)
    # Maximum numerisch suchen, dann exakten Kandidaten bestätigen
    t_num = max((k / 1000 for k in range(0, 12001)), key=c)
    assert abs(t_num - 2) < 1e-3
    r["medikament"] = {"t_max": F(2), "c_max": nah(F(5, 2), c(2)), "c'(1)": pruefe_abl(F(6, 5), c, 1)}

    # konkrete Funktion mit f(1)=3, f'(1)=-2, f'(3)=5: f = 27/4 - 11/2 x + 7/4 x^2
    fk = poly(F(27, 4), F(-11, 2), F(7, 4))
    assert wert(fk, 1) == 3 and wert(abl(fk), 1) == -2 and wert(abl(fk), 3) == 5
    fl = lambda x: float(wert(fk, x))
    r["ohne-term"] = {"g'(1)": pruefe_abl(10, lambda x: fl(2 * x + 1), 1),
                      "h'(1)": pruefe_abl(-12, lambda x: fl(x) ** 2, 1),
                      "k'(1)": pruefe_abl(1, lambda x: x * fl(x), 1)}
    return r


def dez(x):
    """Gleitkommazahl als Bruch – für Werte mit e und ln, die im Text gerundet stehen."""
    return F(x)


def nullstelle_bisektion(f, a, b, n=200):
    fa = f(a)
    for _ in range(n):
        m = (a + b) / 2
        if (f(m) > 0) == (fa > 0):
            a, fa = m, f(m)
        else:
            b = m
    return (a + b) / 2


def e_funktion():
    from math import exp, log, e
    r = {}
    f = lambda x: 3 * exp(-0.5 * x)
    x = nullstelle_bisektion(lambda x: f(x) - 1.5, 0, 10)
    r["beispiel"] = {"f'(0)": dez(abl_num(f, 0)), "x": dez(x)}

    r["ableiten"] = {"f'(0)": pruefe_abl(4, lambda x: 4 * exp(x), 0),
                     "g'(0)": pruefe_abl(3, lambda x: exp(3 * x), 0),
                     "h'(0)": pruefe_abl(-10, lambda x: 5 * exp(-2 * x) + x * x, 0),
                     "k'(1)": dez(abl_num(lambda x: exp(x * x), 1))}

    # Gleichungen numerisch lösen (Bisektion), nicht mit ln
    r["gleichungen"] = {"a": dez(nullstelle_bisektion(lambda x: exp(x) - 7, 0, 5)),
                        "b": dez(nullstelle_bisektion(lambda x: 2 * exp(3 * x) - 10, 0, 5)),
                        "c": F(round(nullstelle_bisektion(lambda x: exp(2 * x - 4) - 1, 0, 5), 9)),
                        "d": dez(nullstelle_bisektion(lambda x: exp(2 * x) - 3 * exp(x), 0.1, 5))}

    f = lambda x: x * exp(x)
    xt = nullstelle_bisektion(lambda x: abl_num(f, x), -3, 0)
    assert abl_num(f, xt - 0.1) < 0 < abl_num(f, xt + 0.1)
    r["tiefpunkt"] = {"x_T": F(round(xt, 6)), "y_T": dez(f(xt)),
                      "nullstelle": F(round(nullstelle_bisektion(f, -0.5, 0.7), 9))}

    m = abl_num(lambda x: exp(2 * x), 0)
    b = exp(0)
    # Berührstelle u: Tangente an e^x bei u geht durch den Ursprung ⇔ e^u - u e^u = 0
    u = nullstelle_bisektion(lambda u: exp(u) - u * exp(u), 0, 3)
    r["tangenten"] = {"m": F(round(m, 6)), "b": F(round(b, 9)), "nullstelle": F(round(-b / m, 6)),
                      "u": F(round(u, 6)), "steigung": dez(exp(u))}

    xs = nullstelle_bisektion(lambda x: exp(x) - 4 * exp(-x), -2, 3)
    r["schnittpunkt"] = {"x_S": dez(xs), "y_S": F(round(exp(xs), 6))}

    # a e^(bx): f(0) = 2, f'(0) = -1 – b durch Suche über Brüche, Ableitung numerisch
    a = F(2)
    b = next(F(z, n) for n in (1, 2, 3, 4) for z in range(-12, 13) if abs(2 * F(z, n) - (-1)) == 0)
    fa = lambda x: float(a) * exp(float(b) * x)
    assert abs(abl_num(fa, 0) - (-1)) < 1e-6
    r["parameter"] = {"a": a, "b": b, "f(2)": dez(fa(2)),
                      "x": dez(nullstelle_bisektion(lambda x: fa(x) - 0.5, 0, 10))}

    d = lambda x: exp(x) - x - 1
    xt = nullstelle_bisektion(lambda x: abl_num(d, x), -2, 2)
    r["ungleichung"] = {"x_T": F(round(xt, 6)), "y_T": F(round(d(xt), 9)),
                        "immer_groesser": all(d(k / 100) >= -1e-12 for k in range(-1000, 600))}
    return r


def e_funktion_integral():
    from math import exp, log, sqrt
    r = {}
    I = lambda f, a, b: integral_numerisch(f, a, b, 4000)       # Simpson, unabhängig vom Hauptsatz
    r["beispiel"] = {"integral": dez(I(lambda x: exp(0.5 * x), 0, 2))}

    # Stammfunktion k·e^(…): Koeffizient so wählen, dass F' = f an mehreren Stellen (numerisch)
    def koeff(f, innen_k, innen_b=0.0):
        for kand in [F(z, n) for n in (1, 2, 3, 4) for z in range(-40, 41)]:
            Fk = lambda x, c=float(kand): c * exp(innen_k * x + innen_b)
            if all(abs(abl_num(Fk, x) - f(x)) < 1e-6 for x in (-1, 0, 0.5, 1)):
                return kand
    r["stammfunktionen"] = {"a_koeff": koeff(lambda x: 3 * exp(x), 1),
                            "b_koeff": koeff(lambda x: exp(2 * x), 2),
                            "c_koeff": koeff(lambda x: 4 * exp(-0.5 * x), -0.5),
                            "d_koeff": koeff(lambda x: exp(3 * x - 1), 3, -1)}

    r["integrale"] = {"a": dez(I(exp, 0, 1)),
                      "b": F(round(I(lambda x: exp(2 * x), 0, log(2)), 9)),
                      "c": dez(I(lambda x: exp(x) + x, -1, 1))}

    r["substitution"] = {"a": F(round(I(lambda x: (2 * x + 1) ** 3, 0, 1), 9)),
                         "b": F(round(I(lambda x: 1 / sqrt(2 * x + 1), 0, 4), 9))}

    r["zwischen"] = {"A": dez(I(lambda x: abs(exp(x) - exp(-x)), 0, 1))}

    # F(0) = 3 ⇒ C = 3 - 1/2 (Stammfunktion von e^(2x) mit C = 0 ist 1/2 e^(2x), siehe koeff)
    k0 = koeff(lambda x: exp(2 * x), 2)
    C = 3 - k0
    r["punkt"] = {"C": C, "F(1)": dez(float(k0) * exp(2) + float(C))}

    rate = lambda t: 20 * exp(-0.1 * t)
    W = lambda t: I(rate, 0, t)
    grenze = I(rate, 0, 400)                                     # „unendlich“: e^(-40) ist vernachlässigbar
    r["zufluss"] = {"W(10)": dez(W(10)), "grenze": F(round(grenze, 6)),
                    "t": dez(nullstelle_bisektion(lambda t: W(t) - 100, 0, 30, 60))}

    flaeche_k = lambda k: I(lambda x: exp(-k * x), 0, 60 / k)
    k = next(F(1, n) for n in range(1, 20) if abs(flaeche_k(1 / n) - 4) < 1e-6)
    r["unbegrenzt"] = {"k": k, "b": dez(nullstelle_bisektion(lambda b: I(lambda x: exp(-x), 0, b) - 0.9, 0, 10, 60))}
    return r


def wendestellen(p):
    """Nullstellen von f'' mit Vorzeichenwechsel -> Liste (x, f(x))."""
    d2 = abl(abl(p))
    eps = F(1, 1000)
    return [(x, wert(p, x)) for x in nullstellen(d2)
            if (wert(d2, x - eps) > 0) != (wert(d2, x + eps) > 0)]


def kruemmung_wendepunkte():
    r = {}
    p = poly(1, 9, -6, 1)
    (xw, yw), = wendestellen(p)
    m = wert(abl(p), xw)
    r["beispiel"] = {"x_W": xw, "y_W": yw, "m": m, "b": yw - m * xw}

    (xw, yw), = wendestellen(poly(4, 0, -3, 1))
    r["kruemmung"] = {"x_W": xw, "y_W": yw}

    (w1, w2) = wendestellen(poly(0, 0, -6, 0, 1))
    assert w1[1] == w2[1]
    r["zwei"] = {"x_W1": w1[0], "x_W2": w2[0], "y_W": w1[1]}

    p = poly(0, 0, 0, -4, 1)
    (w1, w2) = wendestellen(p)
    r["sattel"] = {"x_W1": w1[0], "y_W1": w1[1], "x_W2": w2[0], "y_W2": w2[1],
                   "sattel": wert(abl(p), w1[0]) == 0 and wert(abl(p), w2[0]) != 0,
                   "wendepunkt_g": len(wendestellen(poly(0, 0, 0, 0, 1))) > 0}

    p = poly(1, 0, 3, -1)
    (xw, yw), = wendestellen(p)
    m = wert(abl(p), xw)
    r["wendetangente"] = {"x_W": xw, "y_W": yw, "m": m, "b": yw - m * xw}

    p = stamm(poly(3, -4, 1))                      # f mit f' = x^2 - 4x + 3
    e = extrema(p)
    (xw, _), = wendestellen(p)
    r["ableitungsgraph"] = {"x_H": [x for x, a, _ in e if a == "H"][0],
                            "x_T": [x for x, a, _ in e if a == "T"][0], "x_W": xw}

    N = poly(0, 0, 12, -1)
    (tw, _), = wendestellen(N)
    tm, Nm = maximum_auf(N, 0, 12)
    r["zuwachs"] = {"t_W": tw, "rate": wert(abl(N), tw), "t_max": tm, "N_max": Nm}

    # a, b durch Suche: Wendepunkt genau bei (1|-2)
    loes = [(a, b) for a in range(-10, 11) for b in range(-10, 11)
            if wendestellen(poly(0, b, a, 1)) == [(1, -2)]]
    (a, b), = loes
    r["parameter"] = {"a": F(a), "b": F(b), "m": wert(abl(poly(0, b, a, 1)), 1)}
    return r


def kurvendiskussion():
    from math import sqrt, atan, degrees
    r = {}

    def punkte(p):
        e = extrema(p)
        return {art: [(x, y) for x, a, y in e if a == art] for art in "HTS"}

    p = poly(0, 0, -3, 1)
    e = punkte(p)
    (xh, yh), = e["H"]; (xt, yt), = e["T"]; (xw, yw), = wendestellen(p)
    r["beispiel"] = {"x_H": xh, "y_H": yh, "x_T": xt, "y_T": yt, "x_W": xw, "y_W": yw}

    def achsensym(p): return all(c == 0 for i, c in enumerate(p) if i % 2 == 1)
    def punktsym(p): return all(c == 0 for i, c in enumerate(p) if i % 2 == 0)
    h = poly(0, 0, 1, 1)
    r["symmetrie"] = {"a_achsensymmetrisch": achsensym(poly(1, 0, -2, 0, 1)),
                      "b_punktsymmetrisch": punktsym(poly(0, 4, 0, -2)),
                      "c_symmetrisch": achsensym(h) or punktsym(h)}

    f = mal(poly(-1, -1), mal(poly(-2, 1), poly(-2, 1)))   # -(x+1)(x-2)^2
    n = nullstellen(f)
    r["faktorisiert"] = {"n1": n[0], "n2": n[-1], "y0": wert(f, 0)}

    p = poly(2, 3, 0, -1)
    e = punkte(p)
    (xt, yt), = e["T"]; (xh, yh), = e["H"]; (xw, yw), = wendestellen(p)
    assert sorted(set(nullstellen(p))) == [-1, 2]
    r["dritter-grad"] = {"x_T": xt, "y_T": yt, "x_H": xh, "y_H": yh, "x_W": xw, "y_W": yw}

    p = poly(0, 0, -2, 0, F(1, 4))
    e = punkte(p)
    t = [x for x, _ in e["T"]]
    assert sorted(t) == [-2, 2] and e["H"] == [(0, 0)]
    fl = lambda x: float(wert(p, F(x)))
    n = nullstelle_bisektion(fl, 1, 4)
    d2 = abl(abl(p))
    xw = nullstelle_bisektion(lambda x: float(wert(d2, F(x))), 0.5, 2)
    # y_W exakt: f hängt nur von x^2 ab, x^2 = 4/3 aus 3x^2 - 4 = 0
    q = poly(0, -2, F(1, 4))                       # f als Polynom in u = x^2
    u = F(4, 3)
    assert abs(float(u) - xw * xw) < 1e-9
    r["vierter-grad"] = {"nullstelle": dez(n), "x_T": max(t), "y_T": wert(p, 2),
                         "x_W": dez(xw), "y_W": wert(q, u)}

    h = poly(0, 0, F(3, 100), F(-1, 1000))
    xk, hk = maximum_auf(h, 0, 20)
    hs = abl(h)
    xs, ms = maximum_auf(hs, 0, 20)
    r["erdwall"] = {"x_K": xk, "h_K": hk, "x_steil": xs, "m": ms,
                    "winkel": dez(degrees(atan(float(ms)))), "geeignet": ms <= F(1, 4)}
    return r


class PolyExp:
    """f(x) = p(x) · e^(q(x)) mit Polynomen p, q (exakte Koeffizienten).
    Ableitung: (p' + p·q') · e^q – gegen die numerische Ableitung kontrolliert."""

    def __init__(self, p, q):
        self.p, self.q = list(p), list(q)

    def __call__(self, x):
        from math import exp
        x = float(x)
        return float(wert(self.p, F(x))) * exp(float(wert(self.q, F(x))))

    def abl(self):
        d = PolyExp(plus(abl(self.p), mal(self.p, abl(self.q))), self.q)
        for x in (-1.3, 0.2, 1.7):
            assert abs(d(x) - abl_num(self, x)) < 1e-6 * max(1, abs(d(x))), "PolyExp.abl"
        return d

    def stellen(self, a=-20, b=20):
        """Nullstellen mit Vorzeichenwechsel (e^q > 0, also nur der Polynomfaktor):
        rational exakt, sonst per Bisektion."""
        exakt = [x for x in nullstellen(self.p)
                 if (wert(self.p, x - F(1, 1000)) > 0) != (wert(self.p, x + F(1, 1000)) > 0)]
        if exakt or len(self.p) <= 2:
            return exakt
        g = lambda x: float(wert(self.p, F(x)))
        raster = [a + k * (b - a) / 4000 for k in range(4001)]
        return [nullstelle_bisektion(g, u, v) for u, v in zip(raster, raster[1:]) if (g(u) > 0) != (g(v) > 0)]


def plus(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]


def e_funktion_untersuchen():
    r = {}
    f = PolyExp(poly(0, 1), poly(0, -1))
    (xh,) = f.abl().stellen()
    (xw,) = f.abl().abl().stellen()
    r["beispiel"] = {"x_H": xh, "y_H": dez(f(xh)), "x_W": xw, "y_W": dez(f(xw))}

    r["unendlich"] = {"a_asymptote": F(round(PolyExp(poly(2), poly(0, -1))(60) + 1, 9)),
                      "b_asymptote": F(round(PolyExp(poly(0, 0, 1), poly(0, -1))(80), 9)),
                      "c_asymptote": F(round(PolyExp(poly(1, 1), poly(0, 1))(-80), 9))}

    f = PolyExp(poly(-1, 1), poly(0, 1))
    (xt,) = f.abl().stellen()
    (xw,) = f.abl().abl().stellen()
    r["tiefpunkt"] = {"nullstelle": nullstellen(f.p)[0], "x_T": xt, "y_T": F(round(f(xt), 9)),
                      "x_W": xw, "y_W": dez(f(xw))}

    f = PolyExp(poly(1), poly(0, 0, F(-1, 2)))
    (xh,) = f.abl().stellen()
    w = f.abl().abl().stellen()
    assert sorted(w) == [-1, 1]
    r["glocke"] = {"x_H": xh, "y_H": F(round(f(xh), 9)), "x_W": max(w), "y_W": dez(f(max(w)))}

    f = PolyExp(poly(0, 0, 1), poly(0, -1))
    e1 = f.abl().stellen()
    d1 = f.abl()
    xt = [x for x in e1 if d1(x - 0.01) < 0 < d1(x + 0.01)][0]
    xh = [x for x in e1 if d1(x - 0.01) > 0 > d1(x + 0.01)][0]
    w1, w2 = sorted(f.abl().abl().stellen())
    r["zwei"] = {"x_T": xt, "x_H": xh, "y_H": dez(f(xh)), "x_W1": dez(w1), "y_W1": dez(f(w1)),
                 "x_W2": dez(w2), "y_W2": dez(f(w2))}

    c = PolyExp(poly(0, 10), poly(0, F(-1, 2)))
    (tm,) = c.abl().stellen()
    (tw,) = c.abl().abl().stellen()
    r["wirkstoff"] = {"t_max": tm, "c_max": dez(c(tm)), "t_W": tw, "rate": dez(c.abl()(tw))}
    return r


def wachstum_zerfall():
    from math import exp
    r = {}
    I = lambda f, a, b: integral_numerisch(f, a, b, 4000)
    los = lambda g, a, b: nullstelle_bisektion(g, a, b, 100)   # Gleichung g(t) = 0 numerisch

    N = lambda t: 500 * exp(0.2 * t)
    r["beispiel"] = {"N(5)": dez(N(5)), "T2": dez(los(lambda t: N(t) - 1000, 0, 20)),
                     "t": dez(los(lambda t: N(t) - 10000, 0, 30))}

    A = lambda t: 2 * exp(0.35 * t)
    r["algen"] = {"A(4)": dez(A(4)), "T2": dez(los(lambda t: A(t) - 4, 0, 10)),
                  "t": dez(los(lambda t: A(t) - 50, 0, 30))}

    k = los(lambda k: exp(-8 * k) - 0.5, 0.001, 1)            # Halbwertszeit 8 Tage
    m = lambda t: 100 * exp(-k * t)
    r["iod"] = {"k": dez(k), "m(20)": dez(m(20)), "t": dez(los(lambda t: m(t) - 1, 0, 200))}

    k = los(lambda k: 1200 * exp(5 * k) - 1800, 0.001, 1)
    P = lambda t: 1200 * exp(k * t)
    r["zwei-werte"] = {"k": dez(k), "P(15)": F(round(P(15), 6)),
                       "T2": dez(los(lambda t: P(t) - 2400, 0, 50))}

    k = los(lambda k: exp(k) - 1.08, 0, 1)
    b = exp(-0.3)
    r["umrechnen"] = {"k": dez(k), "b": dez(b), "abnahme": dez(100 * (1 - b))}

    T = lambda t: 20 + 70 * exp(-0.1 * t)
    r["tee"] = {"T(0)": F(round(T(0), 9)), "grenze": F(round(T(500), 9)),
                "t": dez(los(lambda t: T(t) - 50, 0, 60)), "T'(0)": F(round(abl_num(T, 0), 6)),
                "mittel": dez(I(T, 0, 10) / 10)}

    rate = lambda t: 200 * exp(0.05 * t)
    r["downloads"] = {"D(30)": dez(I(rate, 0, 30)),
                      "x": dez(los(lambda x: I(rate, 0, x) - 10000, 0, 60))}
    return r


def extremum_num(f, a, b, maximum=True, n=200):
    """Globales Extremum auf [a; b] per Rastersuche + Ternärsuche (für Nicht-Polynome)."""
    g = (lambda x: -f(x)) if maximum else f
    raster = [a + k * (b - a) / 2000 for k in range(2001)]
    i = min(range(len(raster)), key=lambda k: g(raster[k]))
    lo, hi = raster[max(i - 1, 0)], raster[min(i + 1, 2000)]
    for _ in range(n):
        m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if g(m1) < g(m2):
            hi = m2
        else:
            lo = m1
    x = (lo + hi) / 2
    return x, f(x)


def extremwertprobleme():
    from math import pi, sqrt, exp
    r = {}
    A = poly(0, 40, -2)
    x, a = maximum_auf(A, 0, 20)
    r["beispiel"] = {"x": x, "y": 40 - 2 * x, "A": a}

    xa, pa = maximum_auf(poly(0, 20, -1), 0, 20)
    Q = plus(mal(poly(0, 1), poly(0, 1)), mal(poly(20, -1), poly(20, -1)))
    xb, qb = maximum_auf([-c for c in Q], 0, 20)
    r["zahlen"] = {"x_a": xa, "P_max": pa, "x_b": xb, "Q_min": -qb}

    V = mal(poly(0, 1), mal(poly(30, -2), poly(30, -2)))
    x, v = maximum_auf(V, 0, 15)
    r["schachtel"] = {"x": x, "V": v}

    u, a = extremum_num(lambda u: 2 * u * (9 - u * u), 0, 3)
    r["rechteck"] = {"breite": dez(2 * u), "hoehe": F(round(9 - u * u, 6)), "A": dez(a)}

    O = lambda r_: 2 * pi * r_ * r_ + 2 * pi * r_ * 1000 / (pi * r_ * r_)
    rr, o = extremum_num(O, 1, 20, maximum=False)
    r["dose"] = {"r": dez(rr), "h": dez(1000 / (pi * rr * rr)), "O": dez(o)}

    d = lambda x: sqrt((x - 3) ** 2 + sqrt(x) ** 2)          # echter Abstand, nicht d²
    x, dm = extremum_num(d, 0, 10, maximum=False)
    r["abstand"] = {"x": F(round(x, 6)), "y": dez(sqrt(x)), "d": dez(dm)}

    D = lambda u: 0.5 * u * 4 * exp(-0.5 * u)
    u, dm = extremum_num(D, 0, 40)
    r["dreieck"] = {"u": F(round(u, 6)), "D_max": dez(dm)}
    return r


def loese_lgs(A, b):
    """Gauß-Verfahren exakt mit Brüchen; eindeutige Lösung erwartet."""
    n = len(A)
    M = [[F(x) for x in zeile] + [F(y)] for zeile, y in zip(A, b)]
    for s in range(n):
        p = next(z for z in range(s, n) if M[z][s] != 0)
        M[s], M[p] = M[p], M[s]
        for z in range(n):
            if z != s and M[z][s] != 0:
                q = M[z][s] / M[s][s]
                M[z] = [u - q * v for u, v in zip(M[z], M[s])]
    return [M[i][n] / M[i][i] for i in range(n)]


def steckbrief(exponenten, bedingungen):
    """Ansatz f = Σ k_i · x^e_i. Bedingungen: (ableitung, x0, wert).
    -> Polynom (Koeffizientenliste) und die Koeffizienten zu den Exponenten."""
    def zeile(ord_, x0):
        z = []
        for e in exponenten:
            if e < ord_:
                z.append(F(0))
                continue
            faktor = 1
            for j in range(ord_):
                faktor *= e - j
            z.append(F(faktor) * F(x0) ** (e - ord_))
        return z
    k = loese_lgs([zeile(o, x0) for o, x0, _ in bedingungen], [w for _, _, w in bedingungen])
    p = [F(0)] * (max(exponenten) + 1)
    for e, ki in zip(exponenten, k):
        p[e] = ki
    for o, x0, w in bedingungen:                   # Probe
        q = p
        for _ in range(o):
            q = abl(q)
        assert wert(q, x0) == w
    return p, dict(zip(exponenten, k))


def rekonstruktion():
    from math import atan, degrees
    r = {}
    art = lambda p, x: [a for xx, a, _ in extrema(p) if xx == x]

    p, k = steckbrief([3, 2, 1, 0], [(0, 0, 0), (2, 0, 0), (0, -1, 2), (1, -1, 0)])
    assert art(p, -1) == ["H"] and [x for x, _ in wendestellen(p)] == [0]
    r["beispiel"] = {"a": k[3], "b": k[2], "c": k[1], "d": k[0]}

    p, k = steckbrief([2, 1, 0], [(0, 0, 1), (0, 1, 0), (0, 3, 4)])
    r["parabel"] = {"a": k[2], "b": k[1], "c": k[0]}

    # Scheitel (2|-3): Punkt + waagrechte Tangente, dazu P(0|1)
    p, k = steckbrief([2, 1, 0], [(0, 2, -3), (1, 2, 0), (0, 0, 1)])
    r["scheitel"] = {"a": k[2], "b": k[1], "c": k[0]}

    p, k = steckbrief([3, 1], [(0, 2, -4), (1, 2, 0)])
    assert art(p, 2) == ["T"]
    r["punktsymmetrisch"] = {"a": k[3], "c": k[1]}

    p, k = steckbrief([4, 2, 0], [(0, 0, 2), (0, 1, -3), (2, 1, 0)])
    assert 1 in [x for x, _ in wendestellen(p)]
    r["vierter-grad"] = {"a": k[4], "b": k[2], "c": k[0]}

    p, k = steckbrief([3, 2, 1, 0], [(0, 0, 0), (1, 0, 0), (0, 4, 2), (1, 4, 0)])
    xs, ms = maximum_auf(abl(p), 0, 4)
    r["rampe"] = {"a": k[3], "b": k[2], "x_steil": xs, "m": ms, "winkel": dez(degrees(atan(float(ms))))}

    t = poly(3, -2)
    p, k = steckbrief([3, 2, 1, 0], [(0, 0, 2), (0, 1, wert(t, 1)), (1, 1, wert(abl(t), 0)), (2, 1, 0)])
    assert [x for x, _ in wendestellen(p)] == [1]
    r["wendetangente"] = {"a": k[3], "b": k[2], "c": k[1], "d": k[0]}
    return r


# ---------- Geometrie: Vektoren exakt mit Brüchen ----------

def vek(*k):
    return tuple(F(x) for x in k)


def vplus(a, b): return tuple(x + y for x, y in zip(a, b))
def vminus(a, b): return tuple(x - y for x, y in zip(a, b))
def vmal(r, a): return tuple(F(r) * x for x in a)
def skalar(a, b): return sum(x * y for x, y in zip(a, b))
def betrag2(a): return skalar(a, a)


def betrag(a):
    """Exakt, wenn die Wurzel aufgeht, sonst als gerundeter Dezimalwert."""
    from math import sqrt
    try:
        return wurzel_exakt(betrag2(a), F(1, 2))
    except ValueError:
        return dez(sqrt(betrag2(a)))


def kollinear(a, b):
    """-> Faktor r mit b = r·a, sonst None (a ≠ 0)."""
    i = next(k for k, x in enumerate(a) if x != 0)
    r = b[i] / a[i]
    return r if vmal(r, a) == tuple(b) else None


def komponenten(name, v):
    return {f"{name}{i + 1}": x for i, x in enumerate(v)}


def vektoren_grundlagen():
    r = {}
    A, B = vek(1, 2, 3), vek(4, 6, 3)
    AB = vminus(B, A)
    r["beispiel"] = {**komponenten("AB", AB), "laenge": betrag(AB), "M1": vmal(F(1, 2), vplus(A, B))[0]}

    A, B = vek(2, -1, 0), vek(5, 3, 12)
    AB = vminus(B, A)
    assert vminus(A, B) == vmal(-1, AB)
    r["verbindung"] = {**komponenten("AB", AB), "abstand": betrag(AB),
                       **komponenten("M", vmal(F(1, 2), vplus(A, B)))}

    a, b = vek(1, -2, 2), vek(3, 0, -4)
    r["rechnen"] = {**komponenten("s", vplus(a, b)), **komponenten("d", vminus(vmal(2, a), b)),
                    "betrag_a": betrag(a), "betrag_b": betrag(b)}

    k = kollinear(vek(2, -4, 6), vek(-3, 6, -9))
    r["kollinear"] = {"a_kollinear": k is not None, "r": k,
                      "b_kollinear": kollinear(vek(1, 2, 3), vek(2, 4, 5)) is not None}

    A, B, C = vek(1, 0, 2), vek(4, 1, 2), vek(5, 4, 3)
    D = vplus(A, vminus(C, B))
    assert vminus(B, A) == vminus(C, D)            # AB = DC
    S = vmal(F(1, 2), vplus(A, C))
    assert S == vmal(F(1, 2), vplus(B, D))
    r["parallelogramm"] = {**komponenten("D", D), **komponenten("S", S)}

    A, B, C = vek(1, 1, 1), vek(3, 2, 3), vek(5, 1, 1)
    s = [betrag(vminus(B, A)), betrag(vminus(C, B)), betrag(vminus(C, A))]
    r["dreieck"] = {"AB": s[0], "BC": s[1], "AC": s[2], "umfang": sum(s),
                    "gleichschenklig": len(set(s)) == 2}

    A, E, G = vek(0, 0, 0), vek(0, 0, 4), vek(4, 4, 4)
    M = vmal(F(1, 2), vplus(E, G))
    r["wuerfel"] = {"raumdiagonale": betrag(vminus(G, A)), "M3": M[2], "abstand_AM": betrag(vminus(M, A))}
    return r


def rang(M):
    M = [[F(x) for x in z] for z in M]
    rg, spalten = 0, len(M[0])
    for s in range(spalten):
        p = next((z for z in range(rg, len(M)) if M[z][s] != 0), None)
        if p is None:
            continue
        M[rg], M[p] = M[p], M[rg]
        for z in range(len(M)):
            if z != rg and M[z][s] != 0:
                q = M[z][s] / M[rg][s]
                M[z] = [u - q * v for u, v in zip(M[z], M[rg])]
        rg += 1
    return rg


def loesbarkeit(A, b):
    """'eindeutig' | 'keine' | 'unendlich' (über Rang von A und erweiterter Matrix)."""
    ra, rb = rang(A), rang([z + [y] for z, y in zip(A, b)])
    if ra < rb:
        return "keine"
    return "eindeutig" if ra == len(A[0]) else "unendlich"


def linearkombination(a, b, c):
    """r, s mit c = r·a + s·b oder None (3 Gleichungen, 2 Unbekannte)."""
    A = [[a[i], b[i]] for i in range(3)]
    if loesbarkeit(A, list(c)) != "eindeutig":
        return None
    for i, j in [(0, 1), (0, 2), (1, 2)]:
        try:
            r, s = loese_lgs([A[i], A[j]], [c[i], c[j]])
            return r, s
        except StopIteration:
            continue


def linearkombinationen_lgs():
    r = {}
    A = [[1, 1, 1], [2, -1, 1], [1, 2, -1]]
    x = loese_lgs(A, [6, 3, 2])
    r["beispiel"] = dict(zip("xyz", x))

    x = loese_lgs([[1, 2, -1], [2, 1, 1], [-1, 1, 2]], [1, 5, 4])
    r["gauss"] = dict(zip("xyz", x))

    a, b = vek(1, 1, 2), vek(2, -1, 1)
    rs = linearkombination(a, b, vek(5, -1, 4))
    assert vplus(vmal(rs[0], a), vmal(rs[1], b)) == vek(5, -1, 4)
    r["linearkombination"] = {"r": rs[0], "s": rs[1],
                              "d_darstellbar": linearkombination(a, b, vek(1, 2, 4)) is not None}

    A = [[1, 1, 1], [1, -1, 2], [2, 0, 3]]
    pa, pb = loesbarkeit(A, [2, 1, 4]), loesbarkeit(A, [2, 1, 3])
    # angegebene Lösungsschar prüfen
    for t in (F(0), F(1), F(-2), F(7, 3)):
        x = (F(3, 2) - F(3, 2) * t, F(1, 2) + F(1, 2) * t, t)
        assert all(sum(k * v for k, v in zip(z, x)) == w for z, w in zip(A, [2, 1, 3]))
    r["loesbarkeit"] = {"a_loesbar": pa != "keine", "b_unendlich": pb == "unendlich"}

    a, b = vek(1, 0, 2), vek(0, 1, 1)
    abh = lambda c: rang([list(a), list(b), list(c)]) < 3
    r["abhaengig"] = {"a_abhaengig": abh(vek(2, 3, 7)), "b_abhaengig": abh(vek(2, 3, 6))}

    x = loese_lgs([[3, 2, 1], [1, 3, 2], [2, 1, 4]], [F("7.2"), F("6.9"), F("6.3")])
    r["kiosk"] = dict(zip("xyz", x))

    A = lambda a: [[1, 1, 1], [1, 2, 3], [1, 3, a]]
    krit = [a for a in range(-20, 21) if loesbarkeit(A(a), [1, 2, 3]) != "eindeutig"]
    (ak,) = krit
    loes = {tuple(loese_lgs(A(a), [1, 2, 3])) for a in (-3, 0, 1, 4, 6, 10, F(1, 2))}
    (x,) = loes                                    # für alle a ≠ 5 dieselbe Lösung
    r["parameter"] = {"a_krit": F(ak), "unendlich": loesbarkeit(A(ak), [1, 2, 3]) == "unendlich",
                      **dict(zip("xyz", x))}
    return r


def auf_gerade(p, a, u):
    """r mit p = a + r·u oder None."""
    return kollinear(u, vminus(p, a))


def geraden():
    from math import sqrt
    r = {}
    A, B = vek(1, 2, 3), vek(3, 3, 1)
    u = vminus(B, A)
    r["beispiel"] = {**komponenten("u", u), "r_P": auf_gerade(vek(5, 4, -1), A, u),
                     "q_auf": auf_gerade(vek(3, 3, 2), A, u) is not None}

    A, B = vek(2, 0, 1), vek(4, 3, -1)
    u = vminus(B, A)
    P, Q = vplus(A, vmal(2, u)), vplus(A, vmal(-1, u))
    r["aufstellen"] = {**komponenten("u", u), "P1": P[0], "P3": P[2], "Q2": Q[1]}

    a, u = vek(1, -1, 2), vek(2, 1, 3)
    rp = auf_gerade(vek(5, 1, 8), a, u)
    r["punktprobe"] = {"p_auf": rp is not None, "r_P": rp, "q_auf": auf_gerade(vek(3, 0, 4), a, u) is not None}

    A, B = vek(1, 2, 0), vek(7, -1, 6)
    u = vminus(B, A)
    T = vplus(A, vmal(F(1, 3), u))
    rc, rd = auf_gerade(vek(4, F(1, 2), 3), A, u), auf_gerade(vek(9, -2, 8), A, u)
    r["strecke"] = {**komponenten("T", T), "c_strecke": rc is not None and 0 <= rc <= 1,
                    "d_gerade": rd is not None, "d_strecke": rd is not None and 0 <= rd <= 1}

    a, u = vek(1, 2, 4), vek(1, -1, 2)
    def spur(i):
        t = -a[i] / u[i]
        return vplus(a, vmal(t, u))
    s12, s13, s23 = spur(2), spur(1), spur(0)
    r["spurpunkte"] = {"S12_1": s12[0], "S12_2": s12[1], "S13_1": s13[0], "S13_3": s13[2],
                       "S23_2": s23[1], "S23_3": s23[2]}

    P, Q = vek(10, 20, 3), vek(16, 28, F(7, 2))
    u = vminus(Q, P)
    t6 = (6 - P[2]) / u[2]
    ort = vplus(P, vmal(t6, u))
    T = vek(40, 60, 0)
    t1, t2 = (T[0] - P[0]) / u[0], (T[1] - P[1]) / u[1]
    r["flugbahn"] = {"v": F(round(sqrt(betrag2(u)) * 60)), "t_6": t6, "ort1": ort[0], "ort2": ort[1],
                     "ueber_turm": t1 == t2, "hoehe": P[2] + t1 * u[2]}

    a, u = vek(1, 2, 3), vek(2, 1, 2)
    loes = [z for z in range(-20, 21) if auf_gerade(vek(5, z, 7), a, u) is not None]
    (aw,) = loes
    r["parameter"] = {"a": F(aw), "r_moeglich": any(auf_gerade(vek(5, F(z, 4), 8), a, u) is not None
                                                     for z in range(-200, 201))}
    return r


def lage_geraden(a, u, b, v):
    """-> ('identisch'|'parallel'|'schneidend'|'windschief', (r, s) oder None)"""
    if kollinear(u, v) is not None:
        return ("identisch" if auf_gerade(b, a, u) is not None else "parallel"), None
    rs = linearkombination(u, vmal(-1, v), vminus(b, a))
    return ("schneidend", rs) if rs else ("windschief", None)


def lage_geraden_block():
    from math import sqrt
    r = {}
    a, u, b, v = vek(1, 0, 2), vek(1, 2, -1), vek(0, 1, 0), vek(2, 1, 1)
    art, (rr, ss) = lage_geraden(a, u, b, v)
    assert art == "schneidend"
    r["beispiel"] = {"r": rr, "s": ss, **komponenten("S", vplus(a, vmal(rr, u)))}

    a, u = vek(1, 2, 3), vek(2, -1, 4)
    r["parallel"] = {"h_identisch": lage_geraden(a, u, vek(5, 0, 11), vek(-4, 2, -8))[0] == "identisch",
                     "k_identisch": lage_geraden(a, u, vek(0, 0, 0), u)[0] == "identisch"}

    a, u, b, v = vek(1, 1, 0), vek(1, -1, 2), vek(2, -3, 3), vek(1, 2, 1)
    art, (rr, ss) = lage_geraden(a, u, b, v)
    S = vplus(a, vmal(rr, u))
    assert S == vplus(b, vmal(ss, v))
    r["schnittpunkt"] = komponenten("S", S)

    a, u, b, v = vek(1, 0, 0), vek(1, 1, 0), vek(0, 1, 1), vek(1, -1, 1)
    art, _ = lage_geraden(a, u, b, v)
    r["windschief"] = {"kollinear": kollinear(u, v) is not None, "schnittpunkt": art == "schneidend"}

    a, u, b, v = vek(0, 0, 5), vek(4, 3, 0), vek(20, 0, 6), vek(-2, 6, F(-1, 2))
    art, (t1, t2) = lage_geraden(a, u, b, v)
    S = vplus(a, vmal(t1, u))
    p1, p2 = vplus(a, vmal(3, u)), vplus(b, vmal(3, v))
    r["flugzeuge"] = {**komponenten("S", S), "kollision": t1 == t2, "abstand": dez(sqrt(betrag2(vminus(p1, p2))))}

    a, u, v = vek(1, 2, 0), vek(1, 0, 1), vek(0, 1, 1)
    loes = [z for z in range(-20, 21) if lage_geraden(a, u, vek(3, z, 2), v)[0] == "schneidend"]
    (aw,) = loes
    _, (rr, _) = lage_geraden(a, u, vek(3, aw, 2), v)
    assert all(lage_geraden(a, u, vek(3, z, 2), v)[0] == "windschief" for z in (-5, 0, 1, 3, F(5, 2)))
    r["parameter"] = {"a": F(aw), **komponenten("S", vplus(a, vmal(rr, u)))}
    return r


def kreuz(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def winkel(a, b, gerade=False):
    """Winkel in Grad (gerundet als Bruch über dez); bei Geraden mit Betrag."""
    from math import acos, degrees, sqrt
    sp = skalar(a, b)
    if gerade:
        sp = abs(sp)
    return degrees(acos(float(sp) / sqrt(float(betrag2(a) * betrag2(b)))))


def winkel_wert(w):
    """Ganze Gradzahlen exakt, sonst gerundet."""
    return F(round(w)) if abs(w - round(w)) < 1e-9 else dez(w)


def skalarprodukt_winkel():
    from math import sqrt
    r = {}
    a, b = vek(1, 2, 2), vek(2, -1, 2)
    r["beispiel"] = {"skalarprodukt": skalar(a, b), "cos": skalar(a, b) / wurzel_exakt(betrag2(a) * betrag2(b), F(1, 2)),
                     "winkel": winkel_wert(winkel(a, b))}

    sa, sb = skalar(vek(3, -1, 2), vek(1, 4, F(1, 2))), skalar(vek(2, 1, -2), vek(1, 3, 2))
    r["orthogonal"] = {"a_sp": sa, "a_orthogonal": sa == 0, "b_sp": sb, "b_orthogonal": sb == 0}

    r["winkel"] = {"a_winkel": winkel_wert(winkel(vek(1, 0, 1), vek(0, 1, 1))),
                   "b_winkel": winkel_wert(winkel(vek(2, 2, 1), vek(4, 0, -3)))}

    (aw,) = [z for z in range(-20, 21) if skalar(vek(2, z, 3), vek(1, 4, -2)) == 0]
    u, v = vek(1, 0, 2), vek(0, 1, -1)
    n = kreuz(u, v)
    assert skalar(n, u) == 0 == skalar(n, v)
    r["senkrecht"] = {"a": F(aw), **komponenten("n", n)}

    A, B, C = vek(1, 0, 0), vek(3, 2, 1), vek(1, 3, 4)
    al = winkel(vminus(B, A), vminus(C, A))
    be = winkel(vminus(A, B), vminus(C, B))
    ga = winkel(vminus(A, C), vminus(B, C))                 # direkt, nicht über Winkelsumme
    assert abs(al + be + ga - 180) < 1e-9
    r["dreieck"] = {"alpha": dez(al), "beta": dez(be), "gamma": dez(ga)}

    u, v = vek(1, -1, 2), vek(1, 2, 1)
    w = kreuz(u, v)
    assert skalar(w, u) == 0 == skalar(w, v)
    r["schnittwinkel"] = {"winkel": dez(winkel(u, v, gerade=True)), **komponenten("w", w)}

    r["flaeche"] = {"A": dez(sqrt(float(betrag2(kreuz(vminus(B, A), vminus(C, A))))) / 2)}
    return r


def kuerze(n):
    """Normalenvektor durch den ggT teilen (ganzzahlige Einträge)."""
    from math import gcd
    g = 0
    for x in n:
        g = gcd(g, int(x))
    return tuple(x / g for x in n) if g else n


def ebene_aus_punkten(A, B, C):
    """-> (n, d) der Koordinatenform, n gekürzt; prüft alle drei Punkte."""
    n = kuerze(kreuz(vminus(B, A), vminus(C, A)))
    d = skalar(n, A)
    assert skalar(n, B) == d == skalar(n, C)
    return n, d


def in_ebene(P, n, d): return skalar(n, P) == d


def ebenen():
    r = {}
    n, d = ebene_aus_punkten(vek(1, 0, 2), vek(3, 1, 2), vek(1, 2, 3))
    r["beispiel"] = {**komponenten("n", n), "d": d}

    n, d = vek(2, 1, -1), F(4)
    r["punktprobe"] = {"p_in_E": in_ebene(vek(1, 3, 1), n, d), "q_in_E": in_ebene(vek(0, 0, -4), n, d),
                       "r_in_E": in_ebene(vek(2, 1, 0), n, d)}

    r["normalenform"] = {"d": skalar(vek(2, -1, 1), vek(1, 2, 3))}

    n, d = vek(2, 3, 6), F(12)
    r["spurpunkte"] = {f"s{i + 1}": d / n[i] for i in range(3)}

    a, u, v = vek(2, 1, 0), vek(1, 0, 1), vek(0, 2, 1)
    n = vmal(-1, kuerze(kreuz(u, v)))
    d = skalar(n, a)
    for rr, ss in [(1, 1), (-2, 3), (F(1, 2), 5)]:
        assert in_ebene(vplus(a, vplus(vmal(rr, u), vmal(ss, v))), n, d)
    r["umrechnen"] = {**komponenten("n", n), "d": d}

    n, d = vek(1, 2, 2), F(6)
    sp = [vmal(d / n[i], tuple(F(1) if j == i else F(0) for j in range(3))) for i in range(3)]
    u, v = vminus(sp[1], sp[0]), vminus(sp[2], sp[0])
    assert skalar(u, n) == 0 == skalar(v, n) and in_ebene(sp[0], n, d) and kollinear(u, v) is None
    r["zurueck"] = {"s1": sp[0][0], "s2": sp[1][1], "s3": sp[2][2]}

    n, d = ebene_aus_punkten(vek(0, 0, 4), vek(10, 0, 4), vek(10, 3, 6))
    if n[2] < 0:
        n, d = vmal(-1, n), -d
    h = (d - n[0] * 2 - n[1] * 1) / n[2]
    r["dach"] = {"n2": n[1], "n3": n[2], "d": d, "p_auf": in_ebene(vek(5, F(3, 2), 5), n, d), "hoehe": h}
    return r


def gerade_ebene(a, u, n, d):
    """-> ('schnitt', t) | ('parallel', None) | ('in', None)"""
    k, c = skalar(n, u), skalar(n, a)
    if k == 0:
        return ("in" if c == d else "parallel"), None
    return "schnitt", (d - c) / k


def lage_ebenen():
    from math import sqrt, asin, acos, degrees
    r = {}
    n, d = vek(1, -2, 4), F(9)
    _, t = gerade_ebene(vek(0, 0, 0), vek(1, 1, 1), n, d)
    r["beispiel"] = {"t": t, "S1": t}

    n, d = vek(2, 1, -1), F(4)
    a, u = vek(0, 1, 1), vek(1, 1, 1)
    _, t = gerade_ebene(a, u, n, d)
    r["durchstoss"] = komponenten("S", vplus(a, vmal(t, u)))

    n, d = vek(1, 1, 1), F(6)
    r["parallel"] = {"g_parallel": gerade_ebene(vek(1, 1, 1), vek(1, -1, 0), n, d)[0] == "parallel",
                     "h_in_E": gerade_ebene(vek(2, 2, 2), vek(1, 0, -1), n, d)[0] == "in"}

    n, u = vek(2, 1, 2), vek(1, 0, 1)
    r["winkel"] = {"winkel": dez(degrees(asin(abs(float(skalar(n, u))) / sqrt(float(betrag2(n) * betrag2(u))))))}

    n1, n2 = vek(1, 1, 1), vek(1, -1, 0)
    # Schnittgerade über das LGS: x2 = t frei; zwei Punkte (t = 0, t = 1) bestimmen
    pkt = lambda t: tuple(loese_lgs([[1, 1], [1, 0]], [3 - t, 1 + t]))   # Unbekannte x1, x3 bei x2 = t
    p0 = (pkt(0)[0], F(0), pkt(0)[1])
    p1 = (pkt(1)[0], F(1), pkt(1)[1])
    u = vminus(p1, p0)
    assert kollinear(u, kreuz(n1, n2)) is not None and skalar(n1, p0) == 3 and skalar(n2, p0) == 1
    r["schnittgerade"] = komponenten("u", u)

    n, e = vek(0, -2, 3), vek(0, 0, 1)
    w = degrees(acos(abs(float(skalar(n, e))) / sqrt(float(betrag2(n) * betrag2(e)))))
    r["dachneigung"] = {"winkel": dez(w), "x2": (F(12) - 3 * 4) / -2}

    P, v = vek(4, 2, 6), vek(-1, -1, -2)
    _, tb = gerade_ebene(P, v, vek(0, 0, 1), F(0))
    _, tw = gerade_ebene(P, v, vek(1, 0, 1), F(4))
    bo, wa = vplus(P, vmal(tb, v)), vplus(P, vmal(tw, v))
    r["schatten"] = {"boden1": bo[0], "boden2": bo[1], "wand1": wa[0], "wand3": wa[2], "auf_wand": 0 < tw < tb}
    return r


def abstand_punkt_ebene(P, n, d):
    from math import sqrt
    z = abs(skalar(n, P) - d)
    try:
        return z / wurzel_exakt(betrag2(n), F(1, 2))
    except ValueError:
        return dez(float(z) / sqrt(float(betrag2(n))))


def abstaende():
    from math import sqrt
    r = {}
    r["beispiel"] = {"abstand": abstand_punkt_ebene(vek(3, 1, 5), vek(2, 1, 2), F(4))}

    n, d = vek(1, -2, 2), F(1)
    r["punkt-ebene"] = {"d_P": abstand_punkt_ebene(vek(4, 1, 5), n, d), "d_Q": abstand_punkt_ebene(vek(1, 0, 0), n, d)}

    n = vek(2, -1, 2)
    Q = vek(0, -3, 0)
    assert skalar(n, Q) == 3
    r["parallele-ebenen"] = {"abstand": abstand_punkt_ebene(Q, n, F(12))}

    P, n, d = vek(4, 1, 5), vek(2, 1, 2), F(1)
    _, t = gerade_ebene(P, n, n, d)
    Fp = vplus(P, vmal(t, n))
    r["lotfusspunkt"] = {**komponenten("F", Fp), "abstand": betrag(vminus(P, Fp)),
                         "P1": vplus(P, vmal(2 * t, n))[0]}
    assert betrag(vminus(P, Fp)) == abstand_punkt_ebene(P, n, d)

    P, a, u = vek(3, 4, 2), vek(1, 0, 0), vek(1, 1, 0)
    t = skalar(vminus(P, a), u) / betrag2(u)          # Projektion
    Fp = vplus(a, vmal(t, u))
    assert skalar(vminus(P, Fp), u) == 0
    r["punkt-gerade"] = {"F1": Fp[0], "F2": Fp[1], "abstand": dez(sqrt(float(betrag2(vminus(P, Fp)))))}

    A, B, C, S = vek(4, 0, 0), vek(0, 4, 0), vek(0, 0, 2), vek(4, 4, 4)
    n, d = ebene_aus_punkten(A, B, C)
    h2 = (skalar(n, S) - d) ** 2 / betrag2(n)                   # h² exakt
    G2 = betrag2(kreuz(vminus(B, A), vminus(C, A))) / 4          # G² exakt
    V = wurzel_exakt(G2 * h2, F(1, 2)) / 3
    r["pyramide"] = {"h": dez(sqrt(float(h2))), "G": dez(sqrt(float(G2))), "V": V}

    a, u, b, v = vek(1, 0, 0), vek(1, 1, 0), vek(0, 1, 1), vek(1, -1, 1)
    n = kreuz(u, v)
    dd = abs(float(skalar(vminus(b, a), n))) / sqrt(float(betrag2(n)))
    # Gegenprobe: minimaler Abstand numerisch über ein Raster der Parameter
    best = min(sqrt(float(betrag2(vminus(vplus(a, vmal(F(i, 20), u)), vplus(b, vmal(F(j, 20), v))))))
               for i in range(-60, 61) for j in range(-60, 61))
    assert abs(best - dd) < 0.01
    r["windschief"] = {"abstand": dez(dd)}
    return r


def kombinatorik():
    from math import comb, perm, factorial
    from itertools import permutations, combinations, product
    r = {}
    r["beispiel"] = {"geordnet": F(perm(10, 3)), "ungeordnet": F(comb(10, 3))}
    assert len(list(combinations(range(10), 3))) == 120

    pins = [p for p in product(range(10), repeat=4) if len(set(p)) == 4]
    r["zaehlprinzip"] = {"outfits": F(len(list(product(range(4), range(3), range(2))))),
                         "pins_verschieden": F(len(pins))}

    r["anordnungen"] = {"reihe": F(len(list(permutations(range(6))))),
                        "medaillen": F(len(list(permutations(range(6), 3)))),
                        "ananas": F(len(set(permutations("ANANAS"))))}

    r["binomialkoeffizient"] = {"b83": F(len(list(combinations(range(8), 3)))),
                                "b202": F(len(list(combinations(range(20), 2)))),
                                "aufstellung": F(len(list(combinations(range(12), 5))))}

    # Urne: alle 4er-Teilmengen auszählen (0-4 rot, 5-11 blau)
    alle = list(combinations(range(12), 4))
    rot = lambda z: sum(1 for k in z if k < 5)
    r["urne"] = {"genau2": F(sum(rot(z) == 2 for z in alle), len(alle)),
                 "keine": F(sum(rot(z) == 0 for z in alle), len(alle)),
                 "mind1": F(sum(rot(z) >= 1 for z in alle), len(alle))}

    def mind_ein_gewinn(n):           # 4 Gewinne unter 20 Losen, Ziehen ohne Zurücklegen
        p = F(1)
        for i in range(n):
            p *= F(16 - i, 20 - i)
        return 1 - p
    alle = list(combinations(range(20), 3))
    r["lose"] = {"genau1": F(sum(sum(k < 4 for k in z) == 1 for z in alle), len(alle)),
                 "mind1": mind_ein_gewinn(3),
                 "n_min": F(next(n for n in range(1, 21) if mind_ein_gewinn(n) > F(9, 10)))}

    def verschieden(n):
        p = F(1)
        for i in range(n):
            p *= F(365 - i, 365)
        return p
    r["geburtstag"] = {"verschieden": verschieden(25), "gleich": 1 - verschieden(25),
                       "n_min": F(next(n for n in range(1, 100) if 1 - verschieden(n) > F(1, 2)))}
    # Tabellenwerte im Lösungsweg
    for n, w in [(7, "0.1476"), (8, "0.1022"), (9, "0.0681")]:
        assert round(float(1 - mind_ein_gewinn(n)), 4) == float(w), n
    for n, w in [(22, "0.4757"), (23, "0.5073")]:
        assert round(float(1 - verschieden(n)), 4) == float(w), n
    return r


def erw(vert):
    """vert: {wert: wahrscheinlichkeit} -> E"""
    assert sum(vert.values()) == 1, vert
    return sum(x * p for x, p in vert.items())


def var(vert):
    m = erw(vert)
    return sum((x - m) ** 2 * p for x, p in vert.items())


def verteilung(ergebnisse):
    """Liste gleich wahrscheinlicher Werte -> Verteilung"""
    v = {}
    for x in ergebnisse:
        v[x] = v.get(x, 0) + F(1, len(ergebnisse))
    return v


def zufallsgroessen():
    from math import sqrt
    from itertools import product, permutations
    r = {}
    gew = {6: 3, 5: 0}
    r["beispiel"] = {"E": erw(verteilung([F(gew.get(w, -1)) for w in range(1, 7)]))}

    r["gluecksrad"] = {"E": erw(verteilung([F(10)] + [F(2)] * 2 + [F(0)] * 5))}

    v = verteilung([F(max(a, b)) for a, b in product(range(1, 7), repeat=2)])
    r["maximum"] = {"P6": v[6], "E": erw(v)}

    zuege = list(permutations("RRRWW", 2))
    p = F(sum(z == ("R", "R") for z in zuege), len(zuege))
    aus = 5 * p
    r["fair"] = {"p": p, "einsatz": aus, "gewinn400": 400 * (2 - aus)}

    A = {F(0): F(1, 2), F(4): F(1, 2)}
    B = {F(1): F(1, 4), F(2): F(1, 2), F(3): F(1, 4)}
    assert erw(A) == erw(B)
    r["streuung"] = {"E": erw(A), "sigma_A": wurzel_exakt(var(A), F(1, 2)), "sigma_B": dez(sqrt(float(var(B))))}

    a, b = loese_lgs([[1, 1], [1, 4]], [F(4, 5), F(2)])
    v = {F(0): F(1, 5), F(1): a, F(4): b}
    assert erw(v) == 2
    r["parameter"] = {"a": a, "b": b, "V": var(v), "sigma": dez(sqrt(float(var(v))))}

    def gewinn(rep):
        faelle = [(F(60 - 600), F(3, 100)), (F(60) - rep, F(1, 10)), (F(60), F(87, 100))]
        assert sum(p for _, p in faelle) == 1
        return sum(x * p for x, p in faelle)
    # r_max: größtes r (in Cent-Schritten), bei dem der Gewinn >= 20 bleibt
    r_max = max(F(c, 100) for c in range(0, 60001) if gewinn(F(c, 100)) >= 20)
    r["versicherung"] = {"E": gewinn(F(150)), "r_max": r_max}
    assert 2000 * gewinn(F(150)) == 54000
    return r


from functools import lru_cache


def binom_pdf(n, p, k):
    vert = _binom_vert(n, F(p))
    return vert[k] if 0 <= k <= n else F(0)


@lru_cache(maxsize=None)
def _binom_vert(n, p):
    """Exakt durch Auszählen der Pfade per Rekursion (nicht über die Bernoulli-Formel)."""
    # Verteilung schrittweise aufbauen: nach jedem Versuch Treffer oder Niete
    vert = [F(1)]
    for _ in range(n):
        neu = [F(0)] * (len(vert) + 1)
        for i, w in enumerate(vert):
            neu[i] += w * (1 - p)
            neu[i + 1] += w * p
        vert = neu
    return tuple(vert)


@lru_cache(maxsize=None)
def _binom_kum(n, p):
    kum, s = [], F(0)
    for w in _binom_vert(n, p):
        s += w
        kum.append(s)
    return tuple(kum)


def binom_cdf(n, p, k):
    if k < 0:
        return F(0)
    return _binom_kum(n, F(p))[min(k, n)]


def binomialverteilung():
    r = {}
    r["beispiel"] = {"P7": binom_pdf(10, F(7, 10), 7)}

    p = F(1, 6)
    r["bernoulli"] = {"P2": binom_pdf(5, p, 2), "P0": binom_pdf(5, p, 0), "Pmind1": 1 - binom_pdf(5, p, 0)}
    assert round(float(1 - dez(round(float(binom_pdf(5, p, 0)), 4))), 4) == 0.5981

    n, p = 20, F(2, 5)
    r["kumuliert"] = {"a": binom_cdf(n, p, 5), "b": 1 - binom_cdf(n, p, 9),
                      "c": binom_cdf(n, p, 10) - binom_cdf(n, p, 5)}
    assert round(float(binom_cdf(n, p, 9)), 4) == 0.7553 and round(float(binom_cdf(n, p, 10)), 4) == 0.8725

    n, p = 50, F(1, 5)
    mu = sum(k * binom_pdf(n, p, k) for k in range(n + 1))
    v = sum((k - mu) ** 2 * binom_pdf(n, p, k) for k in range(n + 1))
    from math import sqrt
    r["kennwerte"] = {"mu": mu, "sigma": dez(sqrt(float(v))), "ausserhalb": abs(18 - mu) > 2 * sqrt(float(v))}

    nmin = next(n for n in range(1, 200) if 1 - F(5, 6) ** n >= F(95, 100))
    assert round(float(1 - F(5, 6) ** 16), 4) == 0.9459 and round(float(1 - F(5, 6) ** 17), 4) == 0.9549
    r["mindestens"] = {"n": F(nmin)}

    n, p = 50, F(1, 20)
    p0 = binom_pdf(n, p, 0)
    r["qualitaet"] = {"genau2": binom_pdf(n, p, 2), "hoechstens3": binom_cdf(n, p, 3),
                      "mehr5": 1 - binom_cdf(n, p, 5), "c": 1 - binom_pdf(10, p0, 0)}
    assert round(1 - (1 - 0.0769) ** 10, 4) == 0.5508          # Hinweis im Text auf gerundetes Weiterrechnen

    pr = next(F(i, 1000) for i in range(1, 1000) if 1 - binom_pdf(3, F(i, 1000), 0) == F(784, 1000))
    r["p-gesucht"] = {"p": pr, "P4": binom_pdf(10, pr, 4), "hoechstens2": binom_cdf(10, pr, 2)}
    return r


def intervalle():
    from math import sqrt, ceil, floor
    c = 1.96
    r = {}

    def anzahl_intervall(n, p, k):
        mu, s = n * p, sqrt(n * p * (1 - p))
        return ceil(mu - k * s), floor(mu + k * s), s

    u, o, _ = anzahl_intervall(100, 0.5, c)
    r["beispiel"] = {"unten": F(u), "oben": F(o),
                     "exakt": binom_cdf(100, F(1, 2), o) - binom_cdf(100, F(1, 2), u - 1)}

    u, o, s = anzahl_intervall(400, 0.25, 2)
    assert s > 3
    r["sigma"] = {"sigma": dez(s), "unten": F(u), "oben": F(o),
                  "exakt": binom_cdf(400, F(1, 4), o) - binom_cdf(400, F(1, 4), u - 1)}

    def prognose(p, n):
        rad = c * sqrt(p * (1 - p) / n)
        return p - rad, p + rad

    a, b = prognose(0.6, 500)
    r["prognose"] = {"unten": dez(a), "oben": dez(b)}

    a, b = prognose(0.9, 200)
    h = 170 / 200
    r["vertraeglich"] = {"unten": dez(a), "vertraeglich": a <= h <= b}

    r["umfang"] = {"n": F(next(n for n in range(1, 10000) if c * sqrt(0.25 / n) <= 0.03))}

    h, n = 280 / 800, 800
    a, b = prognose(h, n)
    # genau: alle p mit |h-p| <= c*sqrt(p(1-p)/n) – Grenzen per Bisektion
    g = lambda p: abs(h - p) - c * sqrt(p * (1 - p) / n)
    lo = nullstelle_bisektion(g, 0.2, h)
    hi = nullstelle_bisektion(g, h, 0.5)
    r["konfidenz"] = {"a_unten": dez(a), "a_oben": dez(b), "b_unten": dez(lo), "b_oben": dez(hi)}

    h = 0.52
    a, b = prognose(h, 1000)
    r["wahl"] = {"unten": dez(a), "oben": dez(b), "sicher": a > 0.5,
                 "n": F(next(n for n in range(1000, 10000) if prognose(h, n)[0] > 0.5))}
    return r


def normalverteilung():
    from math import exp, sqrt, pi, erf
    r = {}

    def dichte(m, s):
        return lambda x: exp(-(x - m) ** 2 / (2 * s * s)) / (s * sqrt(2 * pi))

    def P(m, s, a, b):
        """Fläche unter der Dichte per Simpson (unabhängig von erf)."""
        a, b = max(a, m - 12 * s), min(b, m + 12 * s)
        return integral_numerisch(dichte(m, s), a, b, 4000)

    def cdf(m, s, x): return P(m, s, -1e9, x)
    # Gegenprobe Simpson gegen erf
    assert abs(cdf(0, 1, 1.3) - 0.5 * (1 + erf(1.3 / sqrt(2)))) < 1e-10

    INF = 1e9
    r["beispiel"] = {"P": dez(cdf(500, 4, 495))}

    f = dichte(20, 3)
    # Hochpunkt und Wendestellen numerisch: f' und f'' mit Vorzeichenwechsel
    d1 = lambda x: (f(x + 1e-4) - f(x - 1e-4)) / 2e-4
    d2 = lambda x: (f(x + 1e-3) - 2 * f(x) + f(x - 1e-3)) / 1e-6
    hx = nullstelle_bisektion(d1, 15, 25)
    w1, w2 = nullstelle_bisektion(d2, 14, hx), nullstelle_bisektion(d2, hx, 26)
    assert abs(hx - 20) < 1e-6 and abs(w1 - 17) < 1e-4 and abs(w2 - 23) < 1e-4
    r["ablesen"] = {"mu": F(round(hx)), "sigma": F(round(w2 - hx)), "hoehe": dez(f(hx)), "flaeche": dez(P(20, 3, 17, 23))}

    r["berechnen"] = {"a": dez(cdf(100, 15, 115)), "b": dez(P(100, 15, 85, 115)), "c": dez(P(100, 15, 130, INF))}

    quantil = lambda m, s, q: nullstelle_bisektion(lambda x: cdf(m, s, x) - q, m - 10 * s, m + 10 * s, 80)
    r["akku"] = {"a": dez(P(12, 1.5, 10, 14)), "b": dez(P(12, 1.5, 15, INF)), "grenze": dez(quantil(12, 1.5, 0.1))}

    s_max = nullstelle_bisektion(lambda s: cdf(500, s, 490) - 0.02, 0.5, 20, 80)
    mu_min = nullstelle_bisektion(lambda m: cdf(m, 6, 490) - 0.02, 490, 530, 80)
    r["sigma-gesucht"] = {"sigma_max": dez(s_max), "mu_min": dez(mu_min)}

    g = dichte(176, 7)
    d2 = lambda x: (g(x + 1e-3) - 2 * g(x) + g(x - 1e-3)) / 1e-6
    w1, w2 = nullstelle_bisektion(d2, 160, 176), nullstelle_bisektion(d2, 176, 192)
    anteil = P(176, 7, 190, INF)
    r["koerpergroesse"] = {"w1": F(round(w1)), "w2": F(round(w2)), "anteil": dez(anteil), "anzahl": dez(120 * anteil)}
    assert abs(w1 - 169) < 1e-3 and abs(w2 - 183) < 1e-3
    return r


def funktionenscharen():
    from math import exp, e
    r = {}
    PARAM = [F(1), F(2), F(3), F(1, 2)]

    def faktor(werte, potenz):
        """werte: {t: y}; prüft y = c·t^potenz für alle t, gibt c zurück"""
        cs = {y / t ** potenz for t, y in werte.items()}
        assert len(cs) == 1, werte
        return cs.pop()

    def punkt(p, art):
        (x, _, y), = [e_ for e_ in extrema(p) if e_[1] == art]
        return x, y

    # Beispiel: f_a = x^3 - 3a^2 x
    T = {a: punkt(poly(0, -3 * a * a, 0, 1), "T") for a in PARAM}
    H = {a: punkt(poly(0, -3 * a * a, 0, 1), "H") for a in PARAM}
    assert faktor({a: x for a, (x, _) in T.items()}, 1) == 1
    r["beispiel"] = {"yT_faktor": faktor({a: y for a, (_, y) in T.items()}, 3),
                     "yH_faktor": faktor({a: y for a, (_, y) in H.items()}, 3)}

    p = poly(0, -4, 1)                       # a = 4
    (x, art, y), = extrema(p)
    assert art == "T" and nullstellen(p) == [0, 4]
    r["parabeln"] = {"xS_bei_4": x, "yS_bei_4": y}
    assert all(wert(poly(0, -a, 1), 0) == 0 for a in range(-5, 6))

    fam = lambda t: poly(0, 0, -3 * t, 1)
    T = {t: punkt(fam(t), "T") for t in PARAM}
    W = {t: wendestellen(fam(t))[0] for t in PARAM}
    assert faktor({t: x for t, (x, _) in T.items()}, 1) == 2 and faktor({t: x for t, (x, _) in W.items()}, 1) == 1
    assert all(punkt(fam(t), "H") == (0, 0) for t in PARAM)
    r["extrema"] = {"yT_faktor": faktor({t: y for t, (_, y) in T.items()}, 3),
                    "yW_faktor": faktor({t: y for t, (_, y) in W.items()}, 3), "yT_bei_1": T[F(1)][1]}

    # Ortskurven: y/x^3 konstant über alle t
    r["ortskurve"] = {"ortW": faktor({x: y for x, y in W.values()}, 3),
                      "ortT": faktor({x: y for x, y in T.values()}, 3),
                      "t_P": next(t for t in [F(k, 2) for k in range(1, 20)] if punkt(fam(t), "T") == (4, -32))}

    sch = lambda a: poly(0, 1 - a, a)
    assert all(wert(sch(a), 0) == 0 and wert(sch(a), 1) == 1 for a in [F(-3), F(1, 2), F(5)])
    a_ex = next(F(z, 3) for z in range(-30, 31) if z and wert(abl(sch(F(z, 3))), 2) == 0)
    (x, art, y), = extrema(sch(a_ex))
    assert x == 2 and art == "H"
    a_st = next(F(z) for z in range(-10, 11) if z and wert(abl(sch(F(z))), 0) == 3)
    r["parameter"] = {"a_extrem": a_ex, "yH": y, "a_steigung": a_st}

    def hoch(k):
        f = lambda x: x * exp(-k * x)
        d = lambda x: (f(x + 1e-6) - f(x - 1e-6)) / 2e-6
        x = nullstelle_bisektion(d, 1e-3, 10)
        return x, f(x)
    for k in (0.5, 1, 3):                         # Ortskurve y = x/e
        x, y = hoch(k)
        assert abs(y - x / e) < 1e-9
    k = next(k for k in range(1, 20) if abs(hoch(k)[0] - 0.25) < 1e-6)
    r["e-schar"] = {"k": F(k), "yH": dez(hoch(k)[1])}

    q = lambda t: poly(0, -3, 0, t)
    assert all(wert(q(t), 0) == 0 and wert(abl(q(t)), 0) == -3 for t in [F(-2), F(1, 4), F(3)])
    keine = all(extrema(q(t)) == [] for t in [F(-1), F(-2), F(-1, 4)])
    pts = {art: (x, y) for x, art, y in extrema(q(F(1, 4)))}
    assert pts["H"][0] == -2 and pts["T"][0] == 2
    assert all(wendestellen(q(t)) == [(0, 0)] for t in [F(-1), F(1, 4), F(2)])
    r["fallunterscheidung"] = {"steigung0": wert(abl(q(F(1, 4))), 0), "yH": pts["H"][1], "yT": pts["T"][1],
                               "extrema_bei_negativem_t": not keine}
    return r


def grenzwert_dq(f, x0):
    """Lokale Änderungsrate über Differenzenquotienten mit kleiner werdendem h (exakt mit Brüchen)."""
    x0 = F(x0)
    werte = [(f(x0 + h) - f(x0)) / h for h in (F(1, 10 ** k) for k in range(3, 9))]
    ziel = F(round(werte[-1] * 10 ** 4), 10 ** 4)          # auf 4 Stellen stabilisiert
    assert abs(werte[-1] - ziel) < F(1, 10 ** 5), werte
    return ziel


def aenderungsrate_ableitung():
    r = {}
    mr = lambda f, a, b: (f(F(b)) - f(F(a))) / (F(b) - F(a))
    q = lambda x: x * x
    m = grenzwert_dq(q, 2)
    r["beispiel"] = {"m": mr(q, 1, 3), "f_strich_2": m, "b": q(F(2)) - m * 2}

    f = lambda x: F(1, 2) * x ** 3 - x
    r["mittlere"] = {"m1": mr(f, 0, 2), "m2": mr(f, -2, 2),
                     "wasser1": F(150 - 120, 12 - 6), "wasser2": F(144 - 150, 15 - 12)}

    r["h-methode"] = {"f_strich_1": grenzwert_dq(lambda x: 3 * x * x, 1)}

    f = lambda x: x ** 3 - 2 * x
    m = grenzwert_dq(f, 1)
    r["tangente"] = {"m": m, "b": f(F(1)) - m}

    p = poly(3, -4, 1)
    x2 = next(F(x) for x in range(-20, 21) if wert(abl(p), x) == 2)
    (xw, art, yw), = extrema(p)
    r["parallel"] = {"x_2": x2, "b": wert(p, x2) - 2 * x2, "x_waagrecht": xw, "y_waagrecht": yw}

    p = poly(0, -3, 0, 1)
    ns = nullstellen(abl(p))
    (xm, art, ym), = extrema(abl(p))
    assert art == "T" and xm == 0 and wendestellen(p)[0][0] == 0
    r["ableitungsgraph"] = {"null1": ns[0], "null2": ns[1], "min_fstrich": ym}

    h = poly(0, 20, -5)
    (tm, art, hm), = extrema(h)
    t_ende = max(nullstellen(h))
    r["ballwurf"] = {"v_mittel": mr(lambda t: wert(h, t), 0, 2), "v3": grenzwert_dq(lambda t: wert(h, t), 3),
                     "t_max": tm, "h_max": hm, "v_ende": grenzwert_dq(lambda t: wert(h, t), t_ende)}
    return r


def ableitungsregeln_grundlagen():
    from math import sqrt, atan, degrees
    r = {}
    def num(f, x, exakt):
        assert pruefe_abl(exakt, f, x), (exakt, abl_num(f, x))
        return F(exakt)
    r["beispiel"] = {"f_strich_1": num(lambda x: 3 * x ** 4 - 2 / x + sqrt(x), 1, F(29, 2))}
    r["potenzregel"] = {"a": num(lambda x: x ** 5, 2, 80), "b": num(lambda x: x ** -2, 2, F(-1, 4)),
                        "c": num(sqrt, 4, F(1, 4)), "d": num(lambda x: x * sqrt(x), 4, 3)}
    r["summe"] = {"f1": wert(abl(poly(-2, 7, -5, 4)), 1), "g1": num(lambda x: 2 / x + 3 * sqrt(x), 1, F(-1, 2))}
    p = poly(0, 1, 0, -2, 1)
    d4 = abl(abl(abl(abl(p))))
    assert abl(d4) == [0]
    r["hoehere"] = {"f2_2": wert(abl(abl(p)), 2), "f3_1": wert(abl(abl(abl(p))), 1)}

    a1 = degrees(atan(wert(abl(poly(-1, 0, 1)), 1)))
    s1, s2 = wert(abl(poly(0, 0, 1)), 1), wert(abl(poly(2, 0, -1)), 1)
    assert wert(poly(0, 0, 1), 1) == wert(poly(2, 0, -1), 1) == 1
    d = abs(degrees(atan(s1)) - degrees(atan(s2)))
    r["schnittwinkel"] = {"a": dez(a1), "b": dez(min(d, 180 - d))}

    r["umformen"] = {"f2": num(lambda x: (x * x + 1) / x, 2, F(3, 4)), "g2": num(lambda x: (2 * x - 1) ** 2, 2, 12)}

    # Tangente an sqrt(x) durch Q(-4|0): Berührstelle a durch Probieren, Tangente muss durch Q gehen
    def t_durch_Q(a):
        m = abl_num(sqrt, a)
        return m * (-4 - a) + sqrt(a)
    a = next(a for a in range(1, 50) if abs(t_durch_Q(a)) < 1e-9)
    m = num(sqrt, a, F(1, 4))
    r["tangente-punkt"] = {"a": F(a), "m": m, "b": 2 - m * a}
    return r


def hypothesentests():
    r = {}
    ge = lambda n, p, k: 1 - binom_cdf(n, p, k - 1)          # P(X >= k)

    def rechts(n, p, a):
        k = min(k for k in range(n + 2) if ge(n, p, k) <= a)
        assert ge(n, p, k - 1) > a
        return k

    def links(n, p, a):
        k = max(k for k in range(-1, n + 1) if (binom_cdf(n, p, k) if k >= 0 else 0) <= a)
        assert binom_cdf(n, p, k + 1) > a
        return k

    n, p = 100, F(1, 10)
    k = rechts(n, p, F(5, 100))
    assert round(float(ge(n, p, k - 1)), 4) == 0.0726
    r["beispiel"] = {"k": F(k), "alpha_echt": ge(n, p, k)}

    r["hypothesen"] = {"p0_a": F(3, 10), "p0_b": F(1, 6), "p0_c": F(1, 2)}

    n, p = 50, F(6, 10)
    k = links(n, p, F(5, 100))
    assert round(float(binom_cdf(n, p, k)), 4) == 0.0314 and round(float(binom_cdf(n, p, k + 1)), 4) == 0.0573
    r["linksseitig"] = {"k": F(k), "abgelehnt": 24 <= k}

    n, p = 80, F(1, 4)
    k = rechts(n, p, F(5, 100))
    assert round(float(ge(n, p, k - 1)), 4) == 0.0805 and round(float(ge(n, p, k)), 4) == 0.0499
    r["rechtsseitig"] = {"k": F(k), "beta": binom_cdf(n, F(35, 100), k - 1)}

    n, p = 200, F(1, 2)
    kl, kr = links(n, p, F(25, 1000)), rechts(n, p, F(25, 1000))
    assert round(float(binom_cdf(n, p, kl)), 4) == 0.02 and round(float(binom_cdf(n, p, kl + 1)), 4) == 0.028
    r["zweiseitig"] = {"links": F(kl), "rechts": F(kr), "alpha_echt": binom_cdf(n, p, kl) + ge(n, p, kr)}

    n, p = 100, F(6, 10)
    k1, k5 = rechts(n, p, F(1, 100)), rechts(n, p, F(5, 100))
    assert round(float(ge(n, p, k1)), 4) == 0.0084 and round(float(ge(n, p, k5)), 4) == 0.0398
    r["medikament"] = {"k_1": F(k1), "beta_1": binom_cdf(n, F(3, 4), k1 - 1),
                       "k_5": F(k5), "beta_5": binom_cdf(n, F(3, 4), k5 - 1)}
    return r



# --------------------------------------------------------------------------
# Abi-Training (inhalte/abi/*.md)
# --------------------------------------------------------------------------

import math as _m


def _d(x, stellen=12):
    """Gleitkommazahl -> Bruch (für gerundet geprüfte Werte)."""
    return F(round(x, stellen))


def _ableitung_num(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)


def _integral_num(f, a, b, n=20000):
    """Simpson, unabhängig von den Stammfunktionen im Text."""
    h = (b - a) / n
    s = f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n))
    return s * h / 3


def _bisektion(g, a, b, n=200):
    ga = g(a)
    for _ in range(n):
        m = (a + b) / 2
        if (g(m) > 0) == (ga > 0):
            a, ga = m, g(m)
        else:
            b = m
    return (a + b) / 2


def abi_biber():
    r = {}
    f = lambda x: 6 / (1 + _m.exp(-x))
    r["1a"] = {"lim_minus": _d(f(-60), 9), "lim_plus": _d(f(60), 9)}
    r["1b"] = {"m": _d((f(1) - f(-1)) / 2), "f'(0)": _d(_ableitung_num(f, 0), 6)}
    fs = lambda x: _ableitung_num(f, x)
    sym = all(abs(fs(-x) - fs(x)) < 1e-6 for x in (0.3, 1.1, 2.7, 4.0))
    r["1c"] = {"achsensymmetrisch": sym, "y_H": _d(max(fs(k / 100) for k in range(-300, 301)), 6)}
    Fst = lambda x: 6 * x + 6 * _m.log(1 + _m.exp(-x))
    assert all(abs(_ableitung_num(Fst, x) - f(x)) < 1e-6 for x in (-3, -0.5, 0, 1.2, 4))
    r["1d"] = {"F(0)": _d(Fst(0))}
    from decimal import localcontext
    with localcontext() as ctx:
        ctx.prec = 60
        Fdez = lambda x: 6 * x + 6 * (1 + (-x).exp()).ln()
        r["1e"] = {"schneidet": any(Fdez(Decimal(x) / 10) <= 0 for x in range(-400, 401))}
    r["1f"] = {"I(2)": _d(_integral_num(f, -2, 2), 9)}
    w = lambda x: 50 / (1 + 4 * _m.exp(-0.3 * x))
    r["2a"] = {"w(0)": _d(w(0)), "x_40": _d(_bisektion(lambda x: w(x) - 40, 0, 50))}
    ws0 = _ableitung_num(w, 0)
    r["2b"] = {"w'(0)": _d(ws0, 6), "t(5)": _d(w(0) + 5 * ws0, 5), "w(5)": _d(w(5))}
    # 2c/2d: Gleichungssystem aus (1)-(3) unabhängig lösen
    a = 60                       # Grenzwert für x -> oo
    b = F(a, 20) - 1             # (1)
    c = _bisektion(lambda c: a / (1 + float(b) * _m.exp(-10 * c)) - 45, 0.001, 5)
    r["2c"] = {"Startwert": F(a) / (1 + b), "Grenze": F(a)}
    r["2d"] = {"a": F(a), "b": b, "c": _d(c)}
    return r


def abi_schar():
    r = {}
    fa = lambda a: poly(2 * a, -3 * a, 0, 1)          # x^3 - 3ax + 2a
    a = next(a for a in range(-10, 11) if wert(fa(a), 0) == 6)
    r["a"] = {"a": F(a)}
    w = [x for x in nullstellen(abl(abl(fa(3))))]
    assert w == [0] and wert(abl(abl(abl(fa(3)))), 0) != 0
    r["b"] = {"x_W": w[0], "y_W_3": wert(fa(3), w[0])}
    # c) Integral linear in a: I(a) = I(0) + a*(I(1) - I(0))
    I0, I1 = integral(fa(0), 0, 2), integral(fa(1), 0, 2)
    r["c"] = {"a": -I0 / (I1 - I0)}
    f = fa(3)
    xs = [_m.sqrt(3), -_m.sqrt(3)]
    fl = lambda x: x ** 3 - 9 * x + 6
    fs = lambda x: 3 * x * x - 9
    xh = [x for x in xs if fs(x - 1e-3) > 0 > fs(x + 1e-3)][0]
    xt = [x for x in xs if fs(x - 1e-3) < 0 < fs(x + 1e-3)][0]
    r["d"] = {"x_H": _d(xh), "y_H": _d(fl(xh)), "y_T": _d(fl(xt))}
    # e) Tangente in P(2|f(2)) selbst bestimmen, Schnittpunkte der Differenz
    m = wert(abl(f), 2)
    t = poly(wert(f, 2) - 2 * m, m)
    diff = [x - y for x, y in zip(f, t + [F(0)] * (len(f) - len(t)))]
    assert mal(mal(poly(-2, 1), poly(-2, 1)), poly(4, 1)) == diff
    q = [x for x in nullstellen(diff) if x != 2]
    r["e"] = {"x_Q": q[0], "y_Q": wert(f, q[0])}
    r["f"] = {"A": abs(integral(diff, q[0], 2))}
    return r


def abi_downloads():
    r = {}
    k = poly(0, 0, 36, -4)
    r["a"] = {"m": (wert(k, 3) - wert(k, 1)) / 2}
    e = [(x, art) for x, art, y in extrema(k) if 0 < x < 9]
    (tmax, art), = e
    assert art == "H"
    r["b"] = {"t_max": tmax, "k_max": wert(k, tmax)}
    (tw,) = [x for x in nullstellen(abl(abl(k))) if 0 < x < 9]
    r["c"] = {"t_W": tw, "k'(3)": wert(abl(k), tw)}
    N = integral(k, 0, 9)
    r["d"] = {"N": N, "mittel": N / 9}
    kf = lambda t: -4 * t ** 3 + 36 * t ** 2
    r["e"] = {"t_halb": _d(_bisektion(lambda t: _integral_num(kf, 0, t, 400) - float(N) / 2, 0.1, 8.9))}
    t1 = _bisektion(lambda t: kf(t) - 300, 0, 6)
    t2 = _bisektion(lambda t: kf(t) - 300, 6, 9)
    r["f"] = {"t1": _d(t1), "t2": _d(t2), "Dauer": _d(t2 - t1)}
    # g) m(t) = a t^3 + b t^2, m'(5) = 0, m(5) = 250  -> LGS
    a, b = loese_lgs([[F(75), F(10)], [F(125), F(25)]], [F(0), F(250)])
    m = poly(0, 0, b, a)
    (ende,) = [x for x in nullstellen(m) if x > 0]
    r["g"] = {"a": a, "b": b, "N2": integral(m, 0, ende)}
    return r


def abi_medikament():
    r = {}
    c = lambda t: 20 * t * _m.exp(-0.5 * t)
    ts = [k / 1000 for k in range(0, 14001)]
    tmax = max(ts, key=c)
    r["a"] = {"t_max": F(round(tmax, 2)), "c_max": _d(c(tmax), 4)}
    cs = lambda t: _ableitung_num(c, t)
    tw = min(ts[1:], key=cs)
    r["b"] = {"t_W": F(round(tw, 2)), "c'(4)": _d(cs(4))}
    r["c"] = {"t1": _d(_bisektion(lambda t: c(t) - 5, 0, 2)), "t2": _d(_bisektion(lambda t: c(t) - 5, 2, 20))}
    Cst = lambda t: (-40 * t - 80) * _m.exp(-0.5 * t)
    assert all(abs(_ableitung_num(Cst, t) - c(t)) < 1e-5 for t in (0.5, 2, 7))
    r["d"] = {"Mittelwert": _d(_integral_num(c, 0, 8) / 8)}
    r["e"] = {"lim": _d(c(200), 9), "t_1mg": _d(_bisektion(lambda t: c(t) - 1, 4, 40))}
    k = 20 / (2 * _m.exp(-1))
    ck = lambda t: k * t * _m.exp(-0.5 * t)
    assert abs(max(ck(t) for t in ts) - 20) < 1e-6
    r["f"] = {"t_max_k": F(round(max(ts, key=ck), 2)), "k": _d(k)}
    return r


def abi_bruecke():
    r = {}
    # f(x) = a x^2 + c mit f(0) = 5, f(10) = 0
    c = F(5)
    a = -c / 100
    f = poly(c, 0, a)
    r["a"] = {"a": a, "c": c}
    r["b"] = {"A": integral(f, -10, 10)}
    m = wert(abl(f), 10)
    r["c"] = {"f'(10)": m, "alpha": _d(_m.degrees(_m.atan(abs(float(m)))))}
    A = lambda u: 2 * u * float(wert(f, F(u)))
    us = [k / 10000 for k in range(1, 100000)]
    u = max(us, key=A)
    r["d"] = {"u": _d(u, 3), "Hoehe": c + a * F(100, 3),   # f(u) mit u^2 = 100/3
              "A_max": _d(A(_m.sqrt(100 / 3))), "Anteil": _d(100 * A(_m.sqrt(100 / 3)) / float(integral(f, -10, 10)))}
    assert abs(u - _m.sqrt(100 / 3)) < 1e-3
    xs = _bisektion(lambda x: float(wert(f, F(x))) - 3, 0, 10)
    r["e"] = {"x_S": _d(xs), "A_oben": _d(_integral_num(lambda x: float(wert(f, F(x))) - 3, -xs, xs, 2000))}
    return r


def abi_teil_a_analysis():
    r = {}
    fa = lambda a: (lambda x: 2 * x * _m.exp(-a * x * x))
    st = {round(_ableitung_num(fa(a), 0), 6) for a in (0.5, 1, 2, 7)}
    (s0,) = st
    sym = all(abs(fa(a)(-x) + fa(a)(x)) < 1e-12 for a in (0.5, 3) for x in (0.4, 1.7))
    r["schar"] = {"f'(0)": F(s0), "punktsymmetrisch": sym}
    b = next(b for b in range(1, 20) if integral(poly(0, 2), 0, b) == 9)
    r["integral"] = {"I": integral(poly(1, -2, 3), 0, 2), "b": F(b)}
    fs = mal(mal(poly(-1, 1), poly(-1, 1)), poly(2, 1))
    stamm_f = [F(0)] + [k / (i + 1) for i, k in enumerate(fs)]
    e = {art: x for x, art, y in extrema(stamm_f)}
    r["ableitung"] = {"x_T": e["T"], "x_S": e["S"]}
    g = lambda x: _m.exp(2 * x - 2)
    mm = _ableitung_num(g, 1)
    n = g(1) - mm
    r["tangente"] = {"m": _d(mm, 6), "n": _d(n, 6), "x_0": _d(-n / mm, 6)}
    return r


def abi_pyramide():
    r = {}
    A, B, C, D, S, O = (-4, -4, 0), (4, -4, 0), (4, 4, 0), (-4, 4, 0), (0, 0, 3), (0, 0, 0)
    sub = lambda p, q: tuple(F(x) - F(y) for x, y in zip(p, q))
    flaeche = lambda p, q, s: _m.sqrt(float(betrag2(kreuz(sub(q, p), sub(s, p))))) / 2
    O_ges = flaeche(A, B, C) + flaeche(A, C, D) + sum(flaeche(p, q, S) for p, q in ((A, B), (B, C), (C, D), (D, A)))
    r["a"] = {"O": _d(O_ges, 9)}
    r["b"] = {"V": F(1, 3) * 64 * S[2]}
    ecken = {A, B, C, D}
    def symmetrisch(n, d):
        n = tuple(F(x) for x in n)
        def spiegel(p):
            k = 2 * (skalar(n, p) - d) / betrag2(n)
            return tuple(F(x) - k * y for x, y in zip(p, n))
        return skalar(n, S) == d and {tuple(spiegel(p)) for p in ecken} == {tuple(map(F, p)) for p in ecken}
    sym = [i for i, (n, d) in enumerate((((1, -1, 0), 0), ((1, 0, 1), 3), ((0, 1, -1), 0)), 1) if symmetrisch(n, d)]
    (nr,) = sym
    r["c"] = {"Symmetrieebene": F(nr)}
    n = kreuz(sub(C, D), sub(S, D))
    g = max(abs(x) for x in n)
    from math import gcd
    t = 0
    for x in n: t = gcd(t, int(x))
    n = tuple(x / t for x in n)
    if n[2] < 0: n = tuple(-x for x in n)
    dE = skalar(n, C)
    assert skalar(n, S) == dE and skalar(n, D) == dE
    r["d"] = {"d": dE}
    r["e"] = {"alpha": _d(_m.degrees(_m.acos(float(abs(n[2])) / _m.sqrt(float(betrag2(n))))))}
    k = dE / betrag2(n)
    Fp = tuple(k * x for x in n)
    r["f"] = {"d": abs(skalar(n, O) - dE) / F(5), "F_y": Fp[1], "F_z": Fp[2]}
    assert betrag2(n) == 25
    u, v = sub(S, A), sub(D, B)
    nn = kreuz(u, v)
    # windschief: nicht parallel und Abstand > 0
    dist = abs(float(skalar(sub(B, A), nn))) / _m.sqrt(float(betrag2(nn)))
    r["g"] = {"windschief": any(x != 0 for x in nn) and dist > 1e-9, "d": _d(dist)}
    return r


def abi_drohnen():
    r = {}
    n, dE = (1, 2, 2), 24
    r["a"] = {"S_x": F(dE, n[0]), "S_y": F(dE, n[1]), "S_z": F(dE, n[2])}
    P, v = (4, 2, 11), (2, -2, -1)
    nb = _m.sqrt(betrag2(n))
    r["b"] = {"v": _d(_m.sqrt(betrag2(v)) * 10), "d": _d(abs(skalar(n, P) - dE) / nb)}
    t = F(dE - skalar(n, P), skalar(n, v))
    Dp = tuple(p + t * x for p, x in zip(P, v))
    r["c"] = {"t_D": t, "D_z": Dp[2]}
    r["d"] = {"phi": _d(_m.degrees(_m.asin(abs(skalar(n, v)) / (nb * _m.sqrt(betrag2(v))))))}
    # Abstand 1 LE vor dem Aufprall: (n·X(t) - d)/|n| = 1
    tP = F(dE + int(nb) - skalar(n, P), skalar(n, v))
    r["e"] = {"t_P": tP, "P_z": P[2] + tP * v[2]}
    Q, w = (10, 0, 4), (0, 2, 1)
    nn = kreuz(v, w)
    PQ = tuple(F(a) - F(b) for a, b in zip(Q, P))
    dist = abs(float(skalar(PQ, nn))) / _m.sqrt(float(betrag2(nn)))
    r["f"] = {"windschief": dist > 1e-9 and any(x != 0 for x in nn), "d": _d(dist), "d_m": _d(dist * 10)}
    s = F(dE - skalar(n, Q), skalar(n, w))
    r["g"] = {"s_L": s, "L_z": Q[2] + s * w[2]}
    return r


def abi_teil_a_geometrie():
    r = {}
    A, B, C = (1, 2, 0), (3, -1, 2), (0, 4, 1)
    Dp = tuple(a + c - b for a, b, c in zip(A, B, C))
    r["parallelogramm"] = {"D_x": F(Dp[0]), "D_y": F(Dp[1]), "D_z": F(Dp[2]),
                           "AB^2": F(betrag2(tuple(b - a for a, b in zip(A, B))))}
    a, b, c = (1, 2, -1), (2, 0, 1), (4, 4, -1)
    rr, ss = loese_lgs([[a[0], b[0]], [a[1], b[1]]], [c[0], c[1]])
    assert rr * a[2] + ss * b[2] == c[2]
    r["linearkombination"] = {"r": rr, "s": ss}
    St, u = (1, 0, 2), (2, 1, -2)
    def auf(p):
        t = F(p[0] - St[0], u[0])
        return all(St[i] + t * u[i] == p[i] for i in range(3))
    r["punktprobe"] = {"P_auf_g": auf((5, 2, -2)), "Q_auf_g": auf((3, 1, 1))}
    # (k,2,-1)·(3,k,4) = 5k - 4 ist linear in k
    f = lambda k: skalar((k, 2, -1), (3, k, 4))
    k = -F(f(0)) / (f(1) - f(0))
    assert f(k) == 0
    r["orthogonal"] = {"k": k}
    return r


def _binom_cdf_f(n, p, k):
    from math import comb
    return sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(0, k + 1))


def abi_fitness():
    r = {}
    pJ, pP_J, pP_Jq = F("0.6"), F("0.75"), F("0.4")
    pP = pJ * pP_J + (1 - pJ) * pP_Jq
    r["1a"] = {"P(P)": pP}
    r["1b"] = {"P_P(J)": pJ * pP_J / pP}
    r["1c"] = {"E(X)": 30 * (1 - pP) + 45 * pP}
    n = 1
    while 1 - binom_cdf(n, F(2, 5), 4) < F(99, 100):
        n += 1
    r["1d"] = {"n": F(n)}
    r["2a"] = {"p_0": F("0.7")}
    k = next(k for k in range(141, 201) if 1 - binom_cdf(200, F(7, 10), k - 1) <= F(5, 100))
    r["2b"] = {"k": F(k), "alpha_echt": _d(float(1 - binom_cdf(200, F(7, 10), k - 1)))}
    r["2c"] = {"beta": _d(float(binom_cdf(200, F(4, 5), k - 1)))}
    return r


def abi_aepfel():
    r = {}
    from statistics import NormalDist
    dichte = lambda m, s: (lambda x: _m.exp(-(x - m) ** 2 / (2 * s * s)) / (s * _m.sqrt(2 * _m.pi)))
    P = lambda a, b: _integral_num(dichte(180, 20), a, b, 4000)
    r["a"] = {"P1": _d(P(160, 200)), "P2": _d(P(220, 180 + 240)), "P3": _d(P(180 - 240, 150))}
    sig = _bisektion(lambda s: _integral_num(dichte(180, s), 220, 180 + 20 * s, 4000) - 0.01, 5, 30)
    assert abs(sig - 40 / NormalDist().inv_cdf(0.99)) < 1e-6
    r["b"] = {"sigma": _d(sig)}
    from math import comb
    from itertools import combinations
    kiste = [1] * 4 + [0] * 16
    zahl = {}
    for aus in combinations(range(20), 6):
        s = sum(kiste[i] for i in aus)
        zahl[s] = zahl.get(s, 0) + 1
    alle = sum(zahl.values())
    r["c"] = {"P_keiner": F(zahl[0], alle), "P_einer": F(zahl[1], alle)}
    mu, s = 400 * 0.08, _m.sqrt(400 * 0.08 * 0.92)
    r["d"] = {"unten": F(_m.ceil(mu - 1.96 * s)), "oben": F(_m.floor(mu + 1.96 * s))}
    r["e"] = {"P": _d(float(binom_cdf(50, F(2, 25), 2)))}
    h = 60 / 500
    e = 1.96 * _m.sqrt(h * (1 - h) / 500)
    r["f"] = {"unten": _d(h - e), "oben": _d(h + e), "verträglich": h - e <= 0.1 <= h + e}
    return r


def abi_teil_a_stochastik():
    r = {}
    from itertools import permutations, product
    urne = "rrrbb"
    zuege = list(permutations(range(5), 2))
    r["urne"] = {"P(rr)": F(sum(urne[i] == urne[j] == "r" for i, j in zuege), len(zuege)),
                 "P(verschieden)": F(sum(urne[i] != urne[j] for i, j in zuege), len(zuege))}
    E = 0 * F("0.5") + 2 * F("0.4") + 10 * F("0.1")
    r["gluecksrad"] = {"E": E, "fair": E == 2}
    wuerfe = list(product("KZ", repeat=4))
    r["bernoulli"] = {"P_genau2": F(sum(w.count("K") == 2 for w in wuerfe), len(wuerfe)),
                      "P_mind1": F(sum("K" in w for w in wuerfe), len(wuerfe))}
    pA, pB, pAB = F("0.4"), F("0.5"), F("0.2")
    r["unabhaengig"] = {"unabhängig": pA * pB == pAB, "P(AuB)": pA + pB - pAB}
    return r

RECHNUNGEN = {
    "abi/abi-pyramide.md": abi_pyramide,
    "abi/abi-drohnen.md": abi_drohnen,
    "abi/abi-teil-a-geometrie.md": abi_teil_a_geometrie,
    "abi/abi-fitness.md": abi_fitness,
    "abi/abi-aepfel.md": abi_aepfel,
    "abi/abi-teil-a-stochastik.md": abi_teil_a_stochastik,
    "abi/abi-schar.md": abi_schar,
    "abi/abi-downloads.md": abi_downloads,
    "abi/abi-medikament.md": abi_medikament,
    "abi/abi-bruecke.md": abi_bruecke,
    "abi/abi-teil-a-analysis.md": abi_teil_a_analysis,
    "abi/abi-biber.md": abi_biber,
    "stochastik/hypothesentests.md": hypothesentests,
    "analysis/ableitungsregeln-grundlagen.md": ableitungsregeln_grundlagen,
    "analysis/aenderungsrate-ableitung.md": aenderungsrate_ableitung,
    "analysis/funktionenscharen.md": funktionenscharen,
    "stochastik/normalverteilung.md": normalverteilung,
    "stochastik/intervalle.md": intervalle,
    "stochastik/binomialverteilung.md": binomialverteilung,
    "stochastik/zufallsgroessen.md": zufallsgroessen,
    "stochastik/kombinatorik.md": kombinatorik,
    "geometrie/abstaende.md": abstaende,
    "geometrie/lage-ebenen.md": lage_ebenen,
    "geometrie/ebenen.md": ebenen,
    "geometrie/skalarprodukt-winkel.md": skalarprodukt_winkel,
    "geometrie/lage-geraden.md": lage_geraden_block,
    "geometrie/geraden.md": geraden,
    "geometrie/linearkombinationen-lgs.md": linearkombinationen_lgs,
    "geometrie/vektoren-grundlagen.md": vektoren_grundlagen,
    "analysis/rekonstruktion.md": rekonstruktion,
    "analysis/extremwertprobleme.md": extremwertprobleme,
    "analysis/wachstum-zerfall.md": wachstum_zerfall,
    "analysis/e-funktion-untersuchen.md": e_funktion_untersuchen,
    "analysis/kurvendiskussion.md": kurvendiskussion,
    "analysis/kruemmung-wendepunkte.md": kruemmung_wendepunkte,
    "analysis/e-funktion-integral.md": e_funktion_integral,
    "analysis/e-funktion.md": e_funktion,
    "analysis/produkt-kettenregel.md": produkt_kettenregel,
    "analysis/integral-anwendungen.md": integral_anwendungen,
    "analysis/flaechen.md": flaechen,
    "analysis/bestand-flaeche.md": bestand_flaeche,
    "analysis/bestimmtes-integral.md": bestimmtes_integral,
    "stochastik/bedingte-wahrscheinlichkeit.md": bedingte_wahrscheinlichkeit,
    "analysis/monotonie-extrempunkte.md": monotonie_extrempunkte,
    "analysis/stammfunktionen.md": stammfunktionen,
}


# --------------------------------------------------------------------------
# Markdown lesen
# --------------------------------------------------------------------------

KOPF = re.compile(r"^(#{2,4})\s+(.*?)\s*(?:\{([^}]*)\})?\s*$")
PRUEFEN = re.compile(r"<!--\s*pruefen:\s*(.+?)\s*=\s*(.+?)\s*-->")


def slug(s):
    s = s.lower().replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def lies_block(pfad):
    """Liefert (aufgaben, pruefungen, bereiche_text)."""
    aufgaben = {}          # id -> {"stufe", "teile": set, "nr"}
    pruefungen = []        # (bereich_id, schluessel, wert_text, zeile)
    texte = {}             # bereich_id -> sichtbarer Text, in dem der Wert stehen soll
    abschnitt = None
    aufgabe = None
    teil = None
    im_code = False
    nr = 0

    for zeilennr, zeile in enumerate(pfad.read_text(encoding="utf-8").splitlines(), 1):
        if zeile.lstrip().startswith("```"):
            im_code = not im_code
        m = None if im_code else KOPF.match(zeile)
        if m:
            ebene, text, attr = len(m.group(1)), m.group(2), m.group(3) or ""
            ids = [t[1:] for t in attr.split() if t.startswith("#")]
            klassen = [t[1:] for t in attr.split() if t.startswith(".")]
            if ebene == 2:
                abschnitt = ids[0] if ids else slug(text)
                aufgabe, teil = None, None
            elif ebene == 3 and abschnitt == "aufgaben":
                nr += 1
                aufgabe = ids[0] if ids else f"aufgabe-{nr}"
                teil = None
                aufgaben[aufgabe] = {
                    "nr": nr,
                    "stufe": next((k for k in klassen if k in ("basis", "mittel", "abi")), None),
                    "unsicher": "unsicher" in klassen,
                    "teile": set(),
                }
            elif ebene == 4 and aufgabe:
                t = text.lower()
                teil = ("hinweis" if t.startswith("hinweis") else
                        "loesungsweg" if t.startswith(("lösungsweg", "loesungsweg")) else
                        "ergebnis" if t.startswith(("ergebnis", "lösung", "loesung")) else t)
                aufgaben[aufgabe]["teile"].add(teil)
            continue

        bereich = (aufgabe + "/" + teil) if (aufgabe and teil) else (aufgabe or abschnitt)
        for p in PRUEFEN.finditer(zeile):
            pruefungen.append((aufgabe or abschnitt, p.group(1).strip(), p.group(2).strip(), zeilennr, bereich))
        texte[bereich] = texte.get(bereich, "") + zeile + "\n"

    return aufgaben, pruefungen, texte


# --------------------------------------------------------------------------
# Vergleichen
# --------------------------------------------------------------------------

def als_dezimal(x, stellen=6):
    if isinstance(x, bool):
        return "ja" if x else "nein"
    d = (Decimal(x.numerator) / Decimal(x.denominator)).quantize(Decimal(1).scaleb(-stellen), ROUND_HALF_UP)
    s = format(d.normalize(), "f")
    return s.replace(".", ",")


def vergleiche(erwartet_text, gerechnet):
    """-> (ok: bool, art: str)"""
    t = erwartet_text.strip().lower()
    if t in ("ja", "nein"):
        if not isinstance(gerechnet, bool):
            return False, "Datei sagt ja/nein, Rechnung liefert eine Zahl"
        return (t == "ja") == gerechnet, "Wahrheitswert"
    if isinstance(gerechnet, bool):
        return False, "Rechnung liefert ja/nein, Datei eine Zahl"
    if "/" in t:
        z, n = t.split("/")
        return F(int(z), int(n)) == gerechnet, "exakt (Bruch)"
    d = Decimal(t.replace(",", "."))
    stellen = max(0, -d.as_tuple().exponent)
    gerundet = (Decimal(gerechnet.numerator) / Decimal(gerechnet.denominator)).quantize(
        Decimal(1).scaleb(-stellen), ROUND_HALF_UP)
    if F(str(d)) == gerechnet:
        return True, "exakt"
    return gerundet == d, f"auf {stellen} Stellen gerundet"


def steht_sichtbar(wert_text, text):
    """Steht der Kontrollwert auch im sichtbaren Ergebnis?"""
    t = wert_text.strip()
    if t.lower() in ("ja", "nein"):
        return None  # nicht prüfbar
    text = text.replace("{,}", ",")
    text = re.sub(r"-\s+", "-", text)          # „- 2x“ wie „-2x“ behandeln
    if "/" in t:
        z, n = t.split("/")
        minus = z.startswith("-")
        z = z.lstrip("-")
        vorne = r"-\s*" if minus else r"(?<!-)"
        return bool(re.search(vorne + r"\\[dt]?frac\{%s\}\{%s\}" % (z, n), text)
                    or re.search(vorne + r"(?<!\d)%s/%s(?!\d)" % (z, n), text))
    return bool(re.search(r"(?<![\d,])%s(?![\d])" % re.escape(t.replace(".", ",")), text))


def main():
    abweichungen = 0
    warnungen = 0
    geprueft = 0

    dateien = sorted(INHALTE.rglob("*.md"))
    for pfad in dateien:
        rel = pfad.relative_to(INHALTE).as_posix()
        print(f"\n{rel}")
        aufgaben, pruefungen, texte = lies_block(pfad)
        rechnung = RECHNUNGEN.get(rel)
        if not rechnung:
            print("  ⚠  Keine Rechnung in tests/nachrechnen.py hinterlegt – Werte werden nicht geprüft.")
            warnungen += 1
            werte = {}
        else:
            werte = rechnung()

        benutzt = set()
        for bereich_id, schluessel, wert_text, zeilennr, bereich in pruefungen:
            geprueft += 1
            gerechnet = werte.get(bereich_id, {}).get(schluessel)
            ort = f"{bereich_id:<18} {schluessel:<14}"
            if gerechnet is None:
                print(f"  ⚠  {ort} = {wert_text:<10} keine Rechnung dazu (Zeile {zeilennr})")
                warnungen += 1
                continue
            benutzt.add((bereich_id, schluessel))
            ok, art = vergleiche(wert_text, gerechnet)
            if ok:
                print(f"  ✓  {ort} = {wert_text:<10} {art}; Skript: {als_dezimal(gerechnet)}")
            else:
                print(f"  ✗  {ort} = {wert_text:<10} ABWEICHUNG – Skript rechnet {als_dezimal(gerechnet)} (Zeile {zeilennr})")
                abweichungen += 1
            sichtbar = steht_sichtbar(wert_text, texte.get(bereich, ""))
            if sichtbar is False:
                print(f"     ⚠  „{wert_text}“ steht nicht sichtbar im Ergebnistext.")
                warnungen += 1

        for aid, werte_aufgabe in werte.items():
            for schluessel in werte_aufgabe:
                if (aid, schluessel) not in benutzt:
                    print(f"  ⚠  {aid}: berechnet „{schluessel}“, aber keine Kontrollzeile in der Datei.")
                    warnungen += 1

        for aid, a in aufgaben.items():
            fehlt = [t for t in ("hinweis", "loesungsweg", "ergebnis") if t not in a["teile"]]
            if fehlt:
                print(f"  ⚠  Aufgabe {a['nr']} ({aid}): es fehlt {', '.join(fehlt)}")
                warnungen += 1
            if not a["stufe"]:
                print(f"  ⚠  Aufgabe {a['nr']} ({aid}): keine Schwierigkeit")
                warnungen += 1
            if not any(p[0] == aid for p in pruefungen):
                print(f"  ⚠  Aufgabe {a['nr']} ({aid}): keine Kontrollzeile <!-- pruefen: … -->")
                warnungen += 1
            if a["unsicher"]:
                print(f"  ⚑  Aufgabe {a['nr']} ({aid}) ist als unsicher markiert.")

    print(f"\n{len(dateien)} Datei(en), {geprueft} Werte geprüft, {abweichungen} Abweichung(en), {warnungen} Warnung(en).")
    return 1 if abweichungen else 0


if __name__ == "__main__":
    sys.exit(main())
