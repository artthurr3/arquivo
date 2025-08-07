nome = input("Digite o nome: ")
email = input("Digite o email: ")

arquivo = open("pessoa.txt" , "a")
arquivo.write("Nome: " + nome + "\n")
arquivo.write("Email: " + email + "\n")
arquivo.close()