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


RECHNUNGEN = {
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
