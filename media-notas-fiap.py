#Função para calcular a média dos CPs (descartando a menor nota)
def calcular_media_checkpoints(notas_cp):
    menor_nota = notas_cp[0]
    soma_total = 0
    for nota in notas_cp: #descobrir a menor nota e calcular o somatório das notas
        if nota < menor_nota:
            menor_nota = nota
        soma_total += nota

    soma_notas_validas = soma_total - menor_nota
    media = soma_notas_validas / 2
    return media

#Função para calcular a media das Sprints
def calcular_media_sprints(notas_sprint):
    soma = 0 #variável acumuladora

    for nota in notas_sprint:
        soma += nota
    media = soma / len(notas_sprint)
    return media

#Função para calcular a nota final de 1 semestre específico
def calcular_media_semestre(notas_cp, notas_sprint, nota_gs):
    media_cp = calcular_media_checkpoints(notas_cp)
    media_sprint = calcular_media_sprints(notas_sprint)

    #Aplicação dos pesos: 20% cp | 20% sprint | 60% gs
    nota_semestre = (media_cp * 0.20) + (media_sprint * 0.20) + (nota_gs * 0.60)
    return nota_semestre

#principal (main)
#1º semestre
cps_semestre1 = [7.0, 7.0, 10.0]
sprints_semestre1 = [8.0, 10.0]
gs_semestre1 = 7.0

notas_semestre1 = calcular_media_semestre(cps_semestre1, sprints_semestre1, gs_semestre1)

#2º semestre
cps_semestre2 = [6.0, 8.0, 10.0]
sprints_semestre2 = [7.0, 9.0]
gs_semestre2 = 8.5

notas_semestre2 = calcular_media_semestre(cps_semestre2, sprints_semestre2, gs_semestre2)

media_final = (notas_semestre1 * 0.40) + (notas_semestre2 * 0.60)

print(f'Nota 1º semestre: {notas_semestre1:.1f}')
print(f'Nota 2º semestre: {notas_semestre2:.1f}')
print(f'Média final: {media_final:.1f}')

'''
TO DO
Função entrada das notas - cp (lista), sprint (lista) e gs (numero simples)
Função para aplicar os pesos de 40% e 60%
Função para imprimir o relatório
Função para verificar status de aprovação (nota >= 60)
'''