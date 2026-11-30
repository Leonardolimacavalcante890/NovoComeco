itens = ["arroz", "feijão", "café"]

arquivo = open("compras.txt", "x")

with open("compras.txt", "r") as arquivo:
    conteudo = arquivo.write("arroz", "feijão", "café")