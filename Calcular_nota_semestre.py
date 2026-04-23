print("Todas as notas variam de 0 a 10 pontos e podem conter valores decimais.")

n = 1 #contador
x = 1 #contador
soma = 0 #acumulador

while n <= 2:
    # Input das notas do semestre
    cp1 = float(input(f"Digite a nota do Checkpoint 1 do {n}º semestre: "))
    cp2 = float(input(f"Digite a nota do Checkpoint 2 do {n}º semestre: "))
    cp3 = float(input(f"Digite a nota do Checkpoint 3 do {n}º semestre: "))
    sp1 = float(input(f"Digite a nota do Sprint 1 do {n}º semestre: "))
    sp2 = float(input(f"Digite a nota do Sprint 2 do {n}º semestre: "))
    gs = float(input(f"Digite a nota da Global Solution do {n}º semestre: "))
    # Identificar menor CP do semestre
    menor = cp1
    if cp2 <= cp1 and cp2 <= cp3:
     menor = cp2
    if cp3 <= cp2 and cp3 <= cp1:
     menor = cp3

    # Calcular media com e sem peso do semestre
    mediaCheckSprint = (cp1 + cp2 + cp3 - menor + sp1 + sp2)
    mediaSemestre = (mediaCheckSprint / 4)*0.4+gs*0.6
    print(f"A média do {n}º semestre é: {mediaSemestre:.1f}")
    n = n + 1