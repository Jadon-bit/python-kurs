schule = "Gymnasium Hückelhoven"
schueler = 900
lehrer = 70
klassen = 32

print(f"Am {schule} lernen zur Zeit etwa {schueler} SchülerInnen in ca. {klassen} Klassen. Sie werden von ungefähr {lehrer} LehrerInnen unterrichtet.")
print(f"Auf jeden Lehrer kommen also durchschnittlich {(900/70*100)/100:.2f} SchülerInnen.")
print(f"Die Zahlen:\n {schueler:04} SchuelerInnen\n {lehrer:04} LehrerInnen\n {klassen:04} Klassen") 