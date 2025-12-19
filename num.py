import random

def generar_numero_es():
    primer_digito = random.choice(['6', '7'])
    resto = ''.join(str(random.randint(0, 9)) for _ in range(8))
    return f"+34 {primer_digito}{resto}"

# Generar varios números
for _ in range(10):
    print(generar_numero_es())
