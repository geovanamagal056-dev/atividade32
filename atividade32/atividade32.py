# O sistema deve ler a média e a frequência do aluno. Ele será aprovado se tiver média ≥ 7 e frequência ≥ 75%. Caso contrário, estará reprovado. Mostre a situação final.
média = float(input("Digite sua média: "))
frequência = int(input("Digite sua frequência em %: "))
if média >= 7 and frequência >= 75:
    print(f"Sua média foi: {média:.2f}, voçê foi aprovado com {frequência}%")
else:
    print(f"Você foi reprovado com: {média:.2f}, e frequência {frequência}%")