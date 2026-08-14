#Função para calcular a média dos CPs (descartando a menor nota)
def calcular_media_checkpoints(notas_cp):
    menor_nota = notas_cp[0]
    soma_total = 0
    for nota in notas_cp:  # descobrir a menor nota e calcular o somatório das notas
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




'''
TO DO
Função entrada das notas - cp (lista), sprint (lista) e gs (numero simples)
Função para aplicar os pesos de 40% e 60%
Função para imprimir o relatório
Função para verificar status de aprovação (nota >= 60)
'''