dados_aluno = ("João", 22, 'Engenharia de Software')
print(dados_aluno[0])
print(dados_aluno[1])
print(dados_aluno[2])

dados_aluno = {
    "idade": 23,
    "nota": 9.5,
    "curso": "Engenharia"
}

dados_aluno["nota"] = 9.6
print(dados_aluno)

del dados_aluno["curso"]
print(dados_aluno)


