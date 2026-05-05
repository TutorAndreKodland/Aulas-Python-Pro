import random
# Crie uma variável que contenha todos os caracteres que a senha do usuário pode ter
senha = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
# Crie uma variável e peça ao usuário que insira o comprimento da senha
comprimento = int(input("Insira o comprimento da senha: "))
# Crie uma variável na qual o programa armazenará a senha gerada
senha_gerada = " "
# Use um loop e a biblioteca random para selecionar um caractere aleatório da variável de caracteres e adicioná-lo à variável da senha gerada
for _ in range(comprimento):
    senha_gerada += random.choice(senha)
# Exiba a senha resultante no console
print("Senha gerada:", senha_gerada)