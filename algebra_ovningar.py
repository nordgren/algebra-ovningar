#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Interaktivt övningsprogram – Kapitel 3: Algebra
30 uppgifter med steg-för-steg-lösningar och facit.
"""

import os
import sys

# ─── Färger ───────────────────────────────────────────────────────────────────────

class C:
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    CYAN    = "\033[96m"
    MAGENTA = "\033[95m"
    RED     = "\033[91m"
    BLUE    = "\033[94m"
    RESET   = "\033[0m"

# ─── Uppgiftsdata ────────────────────────────────────────────────────────────────

EXERCISES = [
    # ══════════════════════════════════════════════════════════════════════════
    #  ALGEBRAISKA UTTRYCK  (1-3 original, 16-18 nya)
    # ══════════════════════════════════════════════════════════════════════════
    {
        "nr": 1, "cat": "Algebraiska uttryck",
        "q": (
            "En rektangel har bredden x cm och l\u00e4ngden \u00e4r 5 cm l\u00e4ngre \u00e4n bredden.\n"
            "a) Teckna ett uttryck f\u00f6r rektangelns omkrets.\n"
            "b) Teckna ett uttryck f\u00f6r rektangelns area.\n"
            "c) Ber\u00e4kna omkretsen och arean om x = 8."
        ),
        "steps": [
            "Identifiera m\u00e5tten:\n"
            "  Bredd = x\n"
            "  L\u00e4ngd = x + 5",
            "a) Omkrets = 2 \u00b7 bredd + 2 \u00b7 l\u00e4ngd\n"
            "   O = 2x + 2(x + 5) = 2x + 2x + 10 = 4x + 10",
            "b) Area = bredd \u00b7 l\u00e4ngd\n"
            "   A = x \u00b7 (x + 5) = x(x + 5)",
            "c) S\u00e4tt in x = 8:\n"
            "   O = 4\u00b78 + 10 = 42 cm\n"
            "   A = 8\u00b7(8+5) = 8\u00b713 = 104 cm\u00b2",
        ],
        "answer": "a) (4x + 10) cm\nb) x(x + 5) cm\u00b2\nc) Omkrets = 42 cm, Area = 104 cm\u00b2",
    },
    {
        "nr": 2, "cat": "Algebraiska uttryck",
        "q": (
            "En talf\u00f6ljd b\u00f6rjar med 5, 9, 13, 17 ...\n"
            "a) Vilken \u00e4r differensen?\n"
            "b) Teckna ett uttryck f\u00f6r det n:e talet i talf\u00f6ljden.\n"
            "c) Vilket \u00e4r det 50:e talet?"
        ),
        "steps": [
            "a) Ber\u00e4kna skillnaden mellan p\u00e5 varandra f\u00f6ljande tal:\n"
            "   9 \u2212 5 = 4,  13 \u2212 9 = 4  \u2192  differensen d = 4",
            "b) Aritmetisk talf\u00f6ljd: a\u2099 = a\u2081 + (n\u22121)\u00b7d\n"
            "   a\u2099 = 5 + (n\u22121)\u00b74 = 5 + 4n \u2212 4 = 4n + 1",
            "c) a\u2085\u2080 = 4\u00b750 + 1 = 201",
        ],
        "answer": "a) 4\nb) 4n + 1\nc) 201",
    },
    {
        "nr": 3, "cat": "Algebraiska uttryck",
        "q": (
            "Emma har x antal 20-kronor och y antal 50-kronor.\n"
            "a) Teckna ett uttryck f\u00f6r hur mycket pengar Emma har sammanlagt.\n"
            "b) Hur mycket har hon om x = 7 och y = 4?"
        ),
        "steps": [
            "a) Varje 20-krona ger 20x kr, varje 50-krona ger 50y kr.\n"
            "   Totalt: (20x + 50y) kr",
            "b) S\u00e4tt in x = 7, y = 4:\n"
            "   20\u00b77 + 50\u00b74 = 140 + 200 = 340 kr",
        ],
        "answer": "a) (20x + 50y) kr\nb) 340 kr",
    },
    # ══════════════════════════════════════════════════════════════════════════
    #  F\u00d6RENKLA UTTRYCK  (4-6 original, 19-21 nya)
    # ══════════════════════════════════════════════════════════════════════════
    {
        "nr": 4, "cat": "F\u00f6renkla uttryck",
        "q": (
            "F\u00f6renkla uttrycken:\n"
            "a) 8x \u2212 (3x + 4)\n"
            "b) 5(2a \u2212 1) \u2212 3(a + 2)"
        ),
        "steps": [
            "a) Ta bort parentesen (minustecken byter tecken inuti):\n"
            "   8x \u2212 3x \u2212 4 = 5x \u2212 4",
            "b) Multiplicera in i b\u00e5da parenteserna:\n"
            "   5\u00b72a \u2212 5\u00b71 \u2212 3\u00b7a \u2212 3\u00b72\n"
            "   = 10a \u2212 5 \u2212 3a \u2212 6\n"
            "   = 7a \u2212 11",
        ],
        "answer": "a) 5x \u2212 4\nb) 7a \u2212 11",
    },
    {
        "nr": 5, "cat": "F\u00f6renkla uttryck",
        "q": (
            "F\u00f6renkla uttrycken:\n"
            "a) 2x(x + 3) \u2212 x(x \u2212 4)\n"
            "b) 3a(2a \u2212 1) + 2a(a + 3)"
        ),
        "steps": [
            "a) Multiplicera in:\n"
            "   2x\u00b2 + 6x \u2212 x\u00b2 + 4x\n"
            "   = x\u00b2 + 10x",
            "b) Multiplicera in:\n"
            "   6a\u00b2 \u2212 3a + 2a\u00b2 + 6a\n"
            "   = 8a\u00b2 + 3a",
        ],
        "answer": "a) x\u00b2 + 10x\nb) 8a\u00b2 + 3a",
    },
    {
        "nr": 6, "cat": "F\u00f6renkla uttryck",
        "q": "F\u00f6renkla uttrycket:\n4x(x + 2y) \u2212 (2x + y)(x \u2212 y)",
        "steps": [
            "Steg 1 \u2013 Utveckla f\u00f6rsta termen:\n"
            "  4x(x + 2y) = 4x\u00b2 + 8xy",
            "Steg 2 \u2013 Utveckla andra termen:\n"
            "  (2x + y)(x \u2212 y) = 2x\u00b2 \u2212 2xy + xy \u2212 y\u00b2\n"
            "                   = 2x\u00b2 \u2212 xy \u2212 y\u00b2",
            "Steg 3 \u2013 Subtrahera:\n"
            "  4x\u00b2 + 8xy \u2212 (2x\u00b2 \u2212 xy \u2212 y\u00b2)\n"
            "  = 4x\u00b2 + 8xy \u2212 2x\u00b2 + xy + y\u00b2\n"
            "  = 2x\u00b2 + 9xy + y\u00b2",
        ],
        "answer": "2x\u00b2 + 9xy + y\u00b2",
    },
    # ══════════════════════════════════════════════════════════════════════════
    #  EKVATIONER  (7-9 original, 22-24 nya)
    # ══════════════════════════════════════════════════════════════════════════
    {
        "nr": 7, "cat": "Ekvationer",
        "q": (
            "L\u00f6s ekvationerna:\n"
            "a) 5x \u2212 3 = 2x + 9\n"
            "b) 4(x + 2) = 3x + 11"
        ),
        "steps": [
            "a) Flytta x-termer till v\u00e4nster, konstanter till h\u00f6ger:\n"
            "   5x \u2212 2x = 9 + 3\n"
            "   3x = 12\n"
            "   x = 4",
            "b) Utveckla parentesen:\n"
            "   4x + 8 = 3x + 11\n"
            "   4x \u2212 3x = 11 \u2212 8\n"
            "   x = 3",
        ],
        "answer": "a) x = 4\nb) x = 3",
    },
    {
        "nr": 8, "cat": "Ekvationer",
        "q": (
            "En rektangel har omkretsen 48 cm. L\u00e4ngden \u00e4r 4 cm l\u00e4ngre\n"
            "\u00e4n bredden. Hur stor \u00e4r rektangelns area?"
        ),
        "steps": [
            "L\u00e5t bredden = b. D\u00e5 \u00e4r l\u00e4ngden = b + 4.",
            "Omkrets: 2(b + b + 4) = 48\n"
            "  2(2b + 4) = 48\n"
            "  4b + 8 = 48\n"
            "  4b = 40\n"
            "  b = 10 cm",
            "L\u00e4ngd = 10 + 4 = 14 cm\n"
            "Area = 10 \u00b7 14 = 140 cm\u00b2",
        ],
        "answer": "140 cm\u00b2",
    },
    {
        "nr": 9, "cat": "Ekvationer",
        "q": (
            "Anders k\u00f6pte en cykel f\u00f6r 25 % rabatt.\n"
            "Han betalade 3 750 kr. Vad kostade cykeln f\u00f6re rabatten?"
        ),
        "steps": [
            "25 % rabatt inneb\u00e4r att Anders betalade 75 % av priset.",
            "S\u00e4tt ursprungspris = p.\n"
            "  0,75 \u00b7 p = 3 750",
            "p = 3 750 / 0,75 = 5 000 kr",
        ],
        "answer": "5 000 kr",
    },
    # ══════════════════════════════════════════════════════════════════════════
    #  PROCENT  (10-11 original, 25-26 nya)
    # ══════════════════════════════════════════════════════════════════════════
    {
        "nr": 10, "cat": "Procent",
        "q": (
            "I en klass med 28 elever \u00e4r 16 flickor.\n"
            "a) Hur m\u00e5nga procent av eleverna \u00e4r flickor?\n"
            "b) Hur m\u00e5nga procent \u00e4r pojkar?"
        ),
        "steps": [
            "a) Andel flickor = 16 / 28 \u2248 0,5714\n"
            "   0,5714 \u00b7 100 \u2248 57,1 %",
            "b) Pojkar = 28 \u2212 16 = 12\n"
            "   12 / 28 \u2248 0,4286 \u2192 42,9 %\n"
            "   (Eller 100 % \u2212 57,1 % = 42,9 %)",
        ],
        "answer": "a) \u2248 57,1 %\nb) \u2248 42,9 %",
    },
    {
        "nr": 11, "cat": "Procent",
        "q": (
            "Priset p\u00e5 en vara h\u00f6jdes med 15 % till 920 kr.\n"
            "Vad kostade varan f\u00f6re h\u00f6jningen?"
        ),
        "steps": [
            "En h\u00f6jning med 15 % inneb\u00e4r nytt pris = 115 % av gammalt.",
            "L\u00e5t gammalt pris = p.\n"
            "  1,15 \u00b7 p = 920",
            "p = 920 / 1,15 = 800 kr",
        ],
        "answer": "800 kr",
    },
    # ══════════════════════════════════════════════════════════════════════════
    #  PROPORTIONER  (12-13 original, 27-28 nya)
    # ══════════════════════════════════════════════════════════════════════════
    {
        "nr": 12, "cat": "Proportioner",
        "q": (
            "Skriv proportionerna i enklaste form:\n"
            "a) 18 kr och 24 kr\n"
            "b) 8 kg och 20 kg"
        ),
        "steps": [
            "a) SGD(18, 24) = 6\n"
            "   18 : 24 = 3 : 4",
            "b) SGD(8, 20) = 4\n"
            "   8 : 20 = 2 : 5",
        ],
        "answer": "a) 3 : 4\nb) 2 : 5",
    },
    {
        "nr": 13, "cat": "Proportioner",
        "q": (
            "Proportionen mellan Sara och hennes brors \u00e5lder \u00e4r 4 : 7.\n"
            "Sara \u00e4r 12 \u00e5r. Hur gammal \u00e4r hennes bror?"
        ),
        "steps": [
            "Sara : bror = 4 : 7  och  Sara = 12",
            "En del = 12 / 4 = 3",
            "Bror = 7 \u00b7 3 = 21 \u00e5r",
        ],
        "answer": "21 \u00e5r",
    },
    # ══════════════════════════════════════════════════════════════════════════
    #  EKVATIONSSYSTEM  (14-15 original, 29-30 nya)
    # ══════════════════════════════════════════════════════════════════════════
    {
        "nr": 14, "cat": "Ekvationssystem",
        "q": (
            "L\u00f6s ekvationssystemet med ers\u00e4ttningsmetoden:\n"
            "  y = 2x + 1\n"
            "  x + y = 10"
        ),
        "steps": [
            "Ers\u00e4tt y i andra ekvationen med (2x + 1):\n"
            "  x + (2x + 1) = 10",
            "F\u00f6renkla:\n"
            "  3x + 1 = 10\n"
            "  3x = 9\n"
            "  x = 3",
            "S\u00e4tt in x = 3 i y = 2x + 1:\n"
            "  y = 2\u00b73 + 1 = 7",
        ],
        "answer": "x = 3, y = 7",
    },
    {
        "nr": 15, "cat": "Ekvationssystem",
        "q": (
            "P\u00e5 ett caf\u00e9 k\u00f6pte Kalle 3 bullar och 2 kakor f\u00f6r 95 kr.\n"
            "Lisa k\u00f6pte 2 bullar och 3 kakor f\u00f6r 100 kr.\n"
            "Hur mycket kostar en bulle respektive en kaka?"
        ),
        "steps": [
            "St\u00e4ll upp ekvationssystem (b = bulle, k = kaka):\n"
            "  3b + 2k = 95   (I)\n"
            "  2b + 3k = 100  (II)",
            "Multiplicera (I) med 3 och (II) med 2:\n"
            "  9b + 6k = 285\n"
            "  4b + 6k = 200",
            "Subtrahera:\n"
            "  5b = 85\n"
            "  b = 17 kr",
            "S\u00e4tt in b = 17 i (I):\n"
            "  3\u00b717 + 2k = 95\n"
            "  51 + 2k = 95\n"
            "  2k = 44\n"
            "  k = 22 kr\n"
            "\nKontroll (II): 2\u00b717 + 3\u00b722 = 34 + 66 = 100 \u2713",
        ],
        "answer": "Bulle: 17 kr, Kaka: 22 kr",
    },
    # ══════════════════════════════════════════════════════════════════════════
    #  NYA UPPGIFTER 16-30
    # ══════════════════════════════════════════════════════════════════════════

    # --- Algebraiska uttryck 16-18 ---
    {
        "nr": 16, "cat": "Algebraiska uttryck",
        "q": (
            "En triangel har basen (2x + 3) cm och h\u00f6jden x cm.\n"
            "a) Teckna ett uttryck f\u00f6r triangelns area.\n"
            "b) Ber\u00e4kna arean om x = 6."
        ),
        "steps": [
            "a) Triangelns area = (bas \u00b7 h\u00f6jd) / 2\n"
            "   A = (2x + 3) \u00b7 x / 2\n"
            "   A = x(2x + 3) / 2  cm\u00b2",
            "b) S\u00e4tt in x = 6:\n"
            "   A = 6\u00b7(12 + 3) / 2 = 6\u00b715 / 2 = 90 / 2 = 45 cm\u00b2",
        ],
        "answer": "a) x(2x + 3) / 2  cm\u00b2\nb) 45 cm\u00b2",
    },
    {
        "nr": 17, "cat": "Algebraiska uttryck",
        "q": (
            "En talf\u00f6ljd b\u00f6rjar med 3, 7, 11, 15 ...\n"
            "a) Vilken \u00e4r differensen?\n"
            "b) Teckna ett uttryck f\u00f6r det n:e talet.\n"
            "c) Vilket \u00e4r det 30:e talet?"
        ),
        "steps": [
            "a) Differens: 7 \u2212 3 = 4",
            "b) a\u2099 = a\u2081 + (n\u22121)\u00b7d = 3 + (n\u22121)\u00b74\n"
            "   = 3 + 4n \u2212 4 = 4n \u2212 1",
            "c) a\u2083\u2080 = 4\u00b730 \u2212 1 = 120 \u2212 1 = 119",
        ],
        "answer": "a) 4\nb) 4n \u2212 1\nc) 119",
    },
    {
        "nr": 18, "cat": "Algebraiska uttryck",
        "q": (
            "Viktor k\u00f6per x antal b\u00f6cker f\u00f6r 85 kr styck och\n"
            "y antal pennor f\u00f6r 12 kr styck.\n"
            "a) Teckna ett uttryck f\u00f6r den totala kostnaden.\n"
            "b) Hur mycket kostar det om x = 3 och y = 5?"
        ),
        "steps": [
            "a) B\u00f6cker: 85x kr, Pennor: 12y kr\n"
            "   Totalt = (85x + 12y) kr",
            "b) 85\u00b73 + 12\u00b75 = 255 + 60 = 315 kr",
        ],
        "answer": "a) (85x + 12y) kr\nb) 315 kr",
    },
    # --- F\u00f6renkla uttryck 19-21 ---
    {
        "nr": 19, "cat": "F\u00f6renkla uttryck",
        "q": (
            "F\u00f6renkla uttrycken:\n"
            "a) 6y \u2212 (2y \u2212 7)\n"
            "b) 4(3b + 2) \u2212 2(5b \u2212 1)"
        ),
        "steps": [
            "a) Minus framf\u00f6r parentes byter tecken:\n"
            "   6y \u2212 2y + 7 = 4y + 7",
            "b) Multiplicera in:\n"
            "   12b + 8 \u2212 10b + 2 = 2b + 10",
        ],
        "answer": "a) 4y + 7\nb) 2b + 10",
    },
    {
        "nr": 20, "cat": "F\u00f6renkla uttryck",
        "q": (
            "F\u00f6renkla uttrycken:\n"
            "a) 3x(2x \u2212 1) + x(x + 5)\n"
            "b) 5a(a + 2) \u2212 2a(3a \u2212 1)"
        ),
        "steps": [
            "a) 3x\u00b72x \u2212 3x\u00b71 + x\u00b7x + x\u00b75\n"
            "   = 6x\u00b2 \u2212 3x + x\u00b2 + 5x\n"
            "   = 7x\u00b2 + 2x",
            "b) 5a\u00b7a + 5a\u00b72 \u2212 2a\u00b73a + 2a\u00b71\n"
            "   = 5a\u00b2 + 10a \u2212 6a\u00b2 + 2a\n"
            "   = \u2212a\u00b2 + 12a",
        ],
        "answer": "a) 7x\u00b2 + 2x\nb) \u2212a\u00b2 + 12a",
    },
    {
        "nr": 21, "cat": "F\u00f6renkla uttryck",
        "q": "F\u00f6renkla uttrycket:\n(3x + 2)(x \u2212 1) \u2212 (x + 4)(x \u2212 3)",
        "steps": [
            "Utveckla f\u00f6rsta parentesmultiplikationen:\n"
            "  (3x + 2)(x \u2212 1) = 3x\u00b2 \u2212 3x + 2x \u2212 2 = 3x\u00b2 \u2212 x \u2212 2",
            "Utveckla andra parentesmultiplikationen:\n"
            "  (x + 4)(x \u2212 3) = x\u00b2 \u2212 3x + 4x \u2212 12 = x\u00b2 + x \u2212 12",
            "Subtrahera:\n"
            "  (3x\u00b2 \u2212 x \u2212 2) \u2212 (x\u00b2 + x \u2212 12)\n"
            "  = 3x\u00b2 \u2212 x \u2212 2 \u2212 x\u00b2 \u2212 x + 12\n"
            "  = 2x\u00b2 \u2212 2x + 10",
        ],
        "answer": "2x\u00b2 \u2212 2x + 10",
    },
    # --- Ekvationer 22-24 ---
    {
        "nr": 22, "cat": "Ekvationer",
        "q": (
            "L\u00f6s ekvationerna:\n"
            "a) 7x + 2 = 3x + 18\n"
            "b) 3(2x \u2212 1) = 5x + 4"
        ),
        "steps": [
            "a) Flytta x-termer till v\u00e4nster:\n"
            "   7x \u2212 3x = 18 \u2212 2\n"
            "   4x = 16\n"
            "   x = 4",
            "b) Utveckla:\n"
            "   6x \u2212 3 = 5x + 4\n"
            "   6x \u2212 5x = 4 + 3\n"
            "   x = 7",
        ],
        "answer": "a) x = 4\nb) x = 7",
    },
    {
        "nr": 23, "cat": "Ekvationer",
        "q": (
            "En rektangel har omkretsen 60 cm. L\u00e4ngden \u00e4r dubbelt\n"
            "s\u00e5 stor som bredden. Ber\u00e4kna rektangelns area."
        ),
        "steps": [
            "L\u00e5t bredden = b.  L\u00e4ngden = 2b.",
            "Omkrets: 2(b + 2b) = 60\n"
            "  2 \u00b7 3b = 60\n"
            "  6b = 60\n"
            "  b = 10 cm",
            "L\u00e4ngd = 2 \u00b7 10 = 20 cm\n"
            "Area = 10 \u00b7 20 = 200 cm\u00b2",
        ],
        "answer": "200 cm\u00b2",
    },
    {
        "nr": 24, "cat": "Ekvationer",
        "q": (
            "Maria k\u00f6pte en jacka med 30 % rabatt.\n"
            "Hon betalade 1 190 kr. Vad kostade jackan f\u00f6re rabatten?"
        ),
        "steps": [
            "30 % rabatt \u2192 Maria betalade 70 % av priset.",
            "0,70 \u00b7 p = 1 190",
            "p = 1 190 / 0,70 = 1 700 kr",
        ],
        "answer": "1 700 kr",
    },
    # --- Procent 25-26 ---
    {
        "nr": 25, "cat": "Procent",
        "q": (
            "I en skola med 450 elever spelar 135 fotboll.\n"
            "a) Hur m\u00e5nga procent av eleverna spelar fotboll?\n"
            "b) Hur m\u00e5nga elever spelar inte fotboll?"
        ),
        "steps": [
            "a) 135 / 450 = 0,30 = 30 %",
            "b) 450 \u2212 135 = 315 elever",
        ],
        "answer": "a) 30 %\nb) 315 elever",
    },
    {
        "nr": 26, "cat": "Procent",
        "q": (
            "Priset p\u00e5 en vara s\u00e4nktes med 20 % till 640 kr.\n"
            "Vad kostade varan f\u00f6re s\u00e4nkningen?"
        ),
        "steps": [
            "20 % s\u00e4nkning \u2192 nytt pris = 80 % av gammalt.",
            "0,80 \u00b7 p = 640",
            "p = 640 / 0,80 = 800 kr",
        ],
        "answer": "800 kr",
    },
    # --- Proportioner 27-28 ---
    {
        "nr": 27, "cat": "Proportioner",
        "q": (
            "Skriv proportionerna i enklaste form:\n"
            "a) 45 min och 60 min\n"
            "b) 150 g och 250 g"
        ),
        "steps": [
            "a) SGD(45, 60) = 15\n"
            "   45 : 60 = 3 : 4",
            "b) SGD(150, 250) = 50\n"
            "   150 : 250 = 3 : 5",
        ],
        "answer": "a) 3 : 4\nb) 3 : 5",
    },
    {
        "nr": 28, "cat": "Proportioner",
        "q": (
            "Proportionen mellan l\u00e4ngden och bredden p\u00e5 en rektangel\n"
            "\u00e4r 5 : 3. L\u00e4ngden \u00e4r 40 cm.\n"
            "Ber\u00e4kna bredden och arean."
        ),
        "steps": [
            "L\u00e4ngd : bredd = 5 : 3\n"
            "En del = 40 / 5 = 8",
            "Bredd = 3 \u00b7 8 = 24 cm",
            "Area = 40 \u00b7 24 = 960 cm\u00b2",
        ],
        "answer": "Bredd = 24 cm, Area = 960 cm\u00b2",
    },
    # --- Ekvationssystem 29-30 ---
    {
        "nr": 29, "cat": "Ekvationssystem",
        "q": (
            "L\u00f6s ekvationssystemet med additionsmetoden:\n"
            "   x + 2y = 10\n"
            "  3x \u2212 2y = 6"
        ),
        "steps": [
            "y-termerna tar ut varandra om vi adderar ekvationerna:\n"
            "  (x + 2y) + (3x \u2212 2y) = 10 + 6\n"
            "  4x = 16\n"
            "  x = 4",
            "S\u00e4tt in x = 4 i f\u00f6rsta ekvationen:\n"
            "  4 + 2y = 10\n"
            "  2y = 6\n"
            "  y = 3",
            "Kontroll i ekvation (II):\n"
            "  3\u00b74 \u2212 2\u00b73 = 12 \u2212 6 = 6  \u2713",
        ],
        "answer": "x = 4, y = 3",
    },
    {
        "nr": 30, "cat": "Ekvationssystem",
        "q": (
            "P\u00e5 en biograf kostar 3 vuxenbiljetter och 2 barnbiljetter 340 kr.\n"
            "2 vuxenbiljetter och 5 barnbiljetter kostar 410 kr.\n"
            "Hur mycket kostar en vuxenbiljett respektive en barnbiljett?"
        ),
        "steps": [
            "St\u00e4ll upp (v = vuxen, b = barn):\n"
            "  3v + 2b = 340  (I)\n"
            "  2v + 5b = 410  (II)",
            "Multiplicera (I) med 5 och (II) med 2 f\u00f6r att eliminera b:\n"
            "  15v + 10b = 1 700\n"
            "   4v + 10b =   820",
            "Subtrahera:\n"
            "  11v = 880\n"
            "  v = 80 kr",
            "S\u00e4tt in i (II):\n"
            "  2\u00b780 + 5b = 410\n"
            "  160 + 5b = 410\n"
            "  5b = 250\n"
            "  b = 50 kr\n"
            "\nKontroll (I): 3\u00b780 + 2\u00b750 = 240 + 100 = 340  \u2713",
        ],
        "answer": "Vuxenbiljett: 80 kr, Barnbiljett: 50 kr",
    },
]

# ─── Kategoriordning och uppgiftsintervall ────────────────────────────────────────

CATEGORY_ORDER = [
    ("Algebraiska uttryck", [1, 2, 3, 16, 17, 18]),
    ("F\u00f6renkla uttryck",    [4, 5, 6, 19, 20, 21]),
    ("Ekvationer",          [7, 8, 9, 22, 23, 24]),
    ("Procent",             [10, 11, 25, 26]),
    ("Proportioner",        [12, 13, 27, 28]),
    ("Ekvationssystem",     [14, 15, 29, 30]),
]

# Snabbuppslag: nr \u2192 index
_IDX = {ex["nr"]: i for i, ex in enumerate(EXERCISES)}

# ─── Hj\u00e4lpfunktioner ─────────────────────────────────────────────────────────────

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def pause(msg="Tryck Enter f\u00f6r att forts\u00e4tta..."):
    input(f"\n{C.DIM}{msg}{C.RESET}")

def header():
    print(f"""
{C.CYAN}{C.BOLD}\u2554\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2557
\u2551         ALGEBRA  \u2013  \u00d6vningsprogram                \u2551
\u2551         Kapitel 3  \u00b7  30 uppgifter                \u2551
\u255a\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u255d{C.RESET}
""")

def print_line(char="\u2500", width=52):
    print(f"{C.DIM}{char * width}{C.RESET}")

# ─── Visa uppgift ────────────────────────────────────────────────────────────────

def show_exercise(ex):
    clear()
    nr = ex["nr"]
    tag = "(NY)" if nr >= 16 else ""
    print(f"\n{C.BOLD}{C.YELLOW}  Uppgift {nr}  {tag}{C.RESET}")
    print(f"  {C.DIM}Kategori: {ex['cat']}{C.RESET}\n")
    print_line()
    print()
    for line in ex["q"].split("\n"):
        print(f"  {line}")
    print()
    print_line()

def exercise_menu(ex):
    """Visar en uppgift och l\u00e5ter anv\u00e4ndaren v\u00e4lja steg/facit/etc."""
    while True:
        show_exercise(ex)
        print(f"""
  {C.GREEN}[S]{C.RESET} Steg-f\u00f6r-steg-l\u00f6sning
  {C.MAGENTA}[F]{C.RESET} Visa facit
  {C.BLUE}[T]{C.RESET} Tillbaka
""")
        val = input(f"  {C.BOLD}V\u00e4lj: {C.RESET}").strip().lower()

        if val == "s":
            show_steps(ex)
        elif val == "f":
            show_answer(ex)
        elif val == "t":
            break

def show_steps(ex):
    """Visa ett steg i taget \u2013 tryck Enter f\u00f6r n\u00e4sta."""
    show_exercise(ex)
    steps = ex["steps"]
    print(f"  {C.GREEN}{C.BOLD}STEG-F\u00d6R-STEG-L\u00d6SNING{C.RESET}")
    print(f"  {C.DIM}(Tryck Enter f\u00f6r n\u00e4sta steg, 'q' f\u00f6r att avbryta){C.RESET}\n")
    for i, step in enumerate(steps, 1):
        print(f"  {C.CYAN}Steg {i}/{len(steps)}:{C.RESET}")
        for line in step.split("\n"):
            print(f"    {C.GREEN}{line}{C.RESET}")
        print()
        if i < len(steps):
            val = input(f"  {C.DIM}[Enter = n\u00e4sta steg | q = avbryt]{C.RESET} ").strip().lower()
            if val == "q":
                return
    pause()

def show_answer(ex):
    show_exercise(ex)
    print(f"  {C.MAGENTA}{C.BOLD}FACIT{C.RESET}\n")
    for line in ex["answer"].split("\n"):
        print(f"    {C.MAGENTA}{line}{C.RESET}")
    pause()

# ─── Meny: visa lista med uppgifter ──────────────────────────────────────────────

def browse_exercises(numbers):
    """L\u00e5t anv\u00e4ndaren bl\u00e4ddra bland uppgifter ur en given nummerlista."""
    idx = 0
    while True:
        ex = EXERCISES[_IDX[numbers[idx]]]
        show_exercise(ex)
        nav = []
        if idx > 0:
            nav.append(f"{C.BLUE}[P]{C.RESET} F\u00f6reg\u00e5ende")
        if idx < len(numbers) - 1:
            nav.append(f"{C.BLUE}[N]{C.RESET} N\u00e4sta")
        nav.append(f"{C.GREEN}[S]{C.RESET} Steg-f\u00f6r-steg")
        nav.append(f"{C.MAGENTA}[F]{C.RESET} Facit")
        nav.append(f"{C.BLUE}[T]{C.RESET} Tillbaka")

        pos = f"({idx+1}/{len(numbers)})"
        print(f"  {C.DIM}{pos}{C.RESET}  {'  '.join(nav)}\n")
        val = input(f"  {C.BOLD}V\u00e4lj: {C.RESET}").strip().lower()

        if val == "n" and idx < len(numbers) - 1:
            idx += 1
        elif val == "p" and idx > 0:
            idx -= 1
        elif val == "s":
            show_steps(ex)
        elif val == "f":
            show_answer(ex)
        elif val == "t":
            break

# ─── S\u00f6k uppgift efter nummer ───────────────────────────────────────────────────

def goto_exercise():
    clear()
    header()
    try:
        nr = int(input(f"  Ange uppgiftsnummer (1\u201330): {C.BOLD}").strip())
        print(C.RESET, end="")
        if nr in _IDX:
            exercise_menu(EXERCISES[_IDX[nr]])
        else:
            print(f"  {C.RED}Uppgift {nr} finns inte.{C.RESET}")
            pause()
    except ValueError:
        print(f"  {C.RED}Ogiltigt nummer.{C.RESET}")
        pause()

# ─── Visa alla facit ────────────────────────────────────────────────────────────

def show_all_answers():
    clear()
    print(f"\n{C.MAGENTA}{C.BOLD}  FACIT \u2013 ALLA 30 UPPGIFTER{C.RESET}\n")
    print_line("\u2550")
    for cat_name, nums in CATEGORY_ORDER:
        print(f"\n  {C.CYAN}{C.BOLD}{cat_name.upper()}{C.RESET}")
        print_line()
        for nr in nums:
            ex = EXERCISES[_IDX[nr]]
            tag = " (NY)" if nr >= 16 else ""
            print(f"  {C.YELLOW}Uppgift {nr}{tag}:{C.RESET}")
            for line in ex["answer"].split("\n"):
                print(f"    {line}")
            print()
    pause()

# ─── Huvudmeny ──────────────────────────────────────────────────────────────────

def main_menu():
    while True:
        clear()
        header()
        print(f"  {C.BOLD}KATEGORIER{C.RESET}\n")
        for i, (cat_name, nums) in enumerate(CATEGORY_ORDER, 1):
            orig = [n for n in nums if n <= 15]
            nya  = [n for n in nums if n > 15]
            label = f"{', '.join(map(str, orig))} + {', '.join(map(str, nya))}"
            print(f"  {C.CYAN}{i}.{C.RESET} {cat_name:<24} {C.DIM}(Uppg. {label}){C.RESET}")
        print()
        print_line()
        print(f"""
  {C.CYAN}7.{C.RESET} Alla uppgifter (1\u201330)
  {C.CYAN}8.{C.RESET} G\u00e5 till uppgift (nummer)
  {C.CYAN}9.{C.RESET} Visa alla facit
  {C.RED}0.{C.RESET} Avsluta
""")
        val = input(f"  {C.BOLD}V\u00e4lj: {C.RESET}").strip()

        if val in ("1", "2", "3", "4", "5", "6"):
            _, nums = CATEGORY_ORDER[int(val) - 1]
            browse_exercises(nums)
        elif val == "7":
            browse_exercises(list(range(1, 31)))
        elif val == "8":
            goto_exercise()
        elif val == "9":
            show_all_answers()
        elif val == "0":
            clear()
            print(f"\n  {C.GREEN}Lycka till med algebran!{C.RESET}\n")
            sys.exit(0)

# ─── Start ──────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print(f"\n\n  {C.GREEN}Hej d\u00e5!{C.RESET}\n")
        sys.exit(0)
