# funcoes.py

def calcular_media(lista_notas):
    """Recebe uma lista de notas e retorna a média."""
    if not lista_notas:
        return 0
    return sum(lista_notas) / len(lista_notas)


def verificar_situacao(media):
    """Retorna a situação do aluno de acordo com a média."""
    if media >= 7:
        return "Aprovado"
    elif 5 <= media < 7:
        return "Recuperação"
    else:
        return "Reprovado"

