# 1.String-Verkettung

# Variablen für die Rechnung.
a: int = 8
b: float = 0.5
c: int = 3
d: float = 0.7

# print Version mit * und + Operatoren.
print(f"auf dem Markt kaufe ich {a} Äpfel und {c} Birnen. Sie kosten zusammen {a * b + c * d} Euro.")

# print Version ohne * und + Operatoren.
print(f"auf dem Markt kaufe ich {a} Äpfel und {c} Birnen. Sie kosten zusammen 6.1 Euro.")

# 2.Rechnen mit Variablen:

# Variablen für die Rechnung.
e: int = 21
f: int = 3
g: int = 17
h: int = 4
ergebnis: int = e * f + g * h

# Printen des Ergebnis.
print(f"Das Ergebnis von {e} * {f} + {g} * {h} = {ergebnis}.")

# Ja , da 131 rauskommt was nur als Ergebnis kommt wenn man Punkt vor Strich berücksichtigt.

# 3. Addition mit verschiedenen Datentypen:

# Variablen für die Rechnung.
z: int = 10
u: str = "3"
i: float = 2.5
l: float = z + int(u) + i

# Printen des Ergebnis.
print(f"Das Ergebnis von {z} + {u} + {i} = {l}.")

# 4. String-Verkettung mit Variablen:

# Variablen für die Rechnung.
v: int = 10
n: int = 5
m: int = 15

# Printen der Gleichsetzung.
print(str(m) + " = " + str(v) + " + " + str(n))

# Weil es nicht die f-strings nutzt und sonst nicht die Zeichen wie + und = anzeigezeigt werden können weil sie strings sind.

# 5. Rest einer Division:

# 18 % 4 = 2
# 21 % 3 = 0
# 10 % 6 = 4
# 0 % 12 = 0

print(18 % 4, 21 % 3, 10 % 6, 0 % 12)

# Nachprüfen der tabelle.

a: int = 10
b: int = 3
c: int = 13

print(f"a = {a} und b = {b}")
print(f"c = {a+b}")
print(f"c = {c+2}")

c: int = 15

print(f"c = {c*b}")
print(f"a = {2*b}")

a: int = 6
c: int = 3

print(f"b = {c}")
print(f"c = {a + b / c}")

c: int = 7

print(f"c = {b % a}")

c: int = 3

print(f"b = {c ** c}")