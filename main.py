def cadastrar_usuario():
    nome = input("Digite o seu nome de usuário: ")
    senha = input("Digite a sua senha: ")

    arquivo = open("usuarios.txt", "a")
    arquivo.write(nome + "," + senha + "\n")
    arquivo.close()

    print("Usuário cadastrado com sucesso!")


def fazer_login():
    nome = input("Digite seu nome de usuário:")
    senha = input("Digite sua senha: ")

    arquivo = open("usuarios.txt", "r")
    
    for linha in arquivo:
        dados = linha.strip().split(",")
        if dados[0] == nome and dados[1] == senha:
            arquivo.close()
            print("Login realizado com sucesso!")
            return nome #retorna o usuário logado
    arquivo.close()
    print("Usuário ou senha incorretos.")
    return None #login falhou

def ler_videos():
    videos = []
    arquivo = open("videos.txt", "r")
    for linha in arquivo:
        if linha.strip() != "":
            dados = linha.strip().split(",")
            videos.append(dados)
    arquivo.close()
    return videos


def buscar_video():
    busca = input("Digite o nome do vídeo: ")

    videos = ler_videos()
    encontrados = []

    for video in videos:
        if busca.lower() in video[1].lower():
            encontrados.append(video)

    if len(encontrados) == 0:
        print("Nenhum vídeo encontrado.")
    else:
        print("/n== Resultados ===")
        for video in encontrados:
            print("ID: " + video[0])         
            print("Título: " + video[1])         
            print("Diretor: " + video[2])         
            print("Ano: " + video[3])         
            print("Gênero: " + video[4])         
            print("ID: " + video[0])                  

def curtir_video(usuario):
    buscar_video()

    id_video = input("Digite o ID do vídeo: ")

    arquivo = open("curtidas.txt", "r")
    curtidas = []
    for linha in arquivo:
        if linha.strip() !="":
            curtidas.append(linha.strip())
    arquivo.close()

    curtida = usuario + "," + id_video

    if curtida in curtidas:
        curtidas.remove(curtida)
        print("Vídeo descurtido!")
    else:
        curtidas.append(curtida)
        print("Vídeo curtido!")

    arquivo = open("curtidas.txt", "w")
    for c in curtidas:
        arquivo.write(c + "\n")
    arquivo.close()
       

def gerenciar_playlists(usuario):
    print("Em construção")

def menu_usuario(usuario):
    while True:
        print("\n === Bem-vindo," + usuario + "! ===")
        print("[1] Buscar vídeo")
        print("[2] Curtir/Descurtir vídeo")
        print("[3] Gerenciar playlists")
        print("[0] Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            buscar_video()
        elif opcao == "2":
            curtir_video(usuario)
        elif opcao == "3":
            gerenciar_playlists(usuario)
        elif opcao == "0":
            print("Saindo...")
            break
        else:
            print("Opção inválida.")

def menu_principal():
    while True:
        print("\n== FEItv ===")
        print("[1] Cadastrar usuário")
        print("[2] Login")
        print("[0] Sair")
        
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_usuario()
        elif opcao == "2":
            usuario = fazer_login()
            if usuario:
                menu_usuario(usuario) 
            print("Até logo!")
            break
        else:
            print("Opção inválida.")


def criar_arquivos():
    arquivos = ["usuarios.txt", "videos.txt", "curtidas.txt", "playlists.txt"]
    
    for nome_arquivo in arquivos:
        arquivo = open(nome_arquivo, "a")
        arquivo.close()

criar_arquivos()        
menu_principal() 
        