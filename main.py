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
    while True:
        print("\n=== Playlists ===")
        print("[1] Criar playlist")
        print("[2] Editar nome da playlist")
        print("[3] Excluir playlist")
        print("[4] Adicionar/remover vídeo da playlist")
        print("[5] Ver minhas playlists")
        print("[0] Voltar")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            criar_playlist(usuario)
        elif opcao == "2":
            editar_playlist(usuario)
        elif opcao == "3":
            excluir_playlist(usuario)
        elif opcao == "4":
            adicionar_remover_video(usuario)
        elif opcao == "5":
            ver_playlists(usuario)
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")

            

def criar_playlist(usuario):
    nome = input("Digite o nome da playlist: ")
    
    arquivo = open("playlists.txt", "r")
    playlists = []
    for linha in arquivo:
        if linha.strip() != "":
            playlists.append(linha.strip())
    arquivo.close()
    
    for playlist in playlists:
        dados = playlist.split(",")
        if dados[0] == usuario and dados[1] == nome:
            print("Você já tem uma playlist com esse nome!")
            return
    
    arquivo = open("playlists.txt", "a")
    arquivo.write(usuario + "," + nome + "\n")
    arquivo.close()
    
    print("Playlist '" + nome + "' criada com sucesso!")

def editar_playlist(usuario):
    playlists = ver_playlists(usuario)
    
    if len(playlists) == 0:
        return
    
    escolha = input("Digite o número da playlist que quer editar: ")
    
    if int(escolha) < 0 or int(escolha) >= len(playlists):
        print("Opção inválida.")
        return
    
    novo_nome = input("Digite o novo nome: ")
    
    playlist_escolhida = playlists[int(escolha)]
    
    
    arquivo = open("playlists.txt", "r")
    linhas = []
    for linha in arquivo:
        if linha.strip() != "":
            linhas.append(linha.strip())
    arquivo.close()
    
 
    arquivo = open("playlists.txt", "w")
    for linha in linhas:
        dados = linha.split(",")
        if dados[0] == usuario and dados[1] == playlist_escolhida[1]:
            dados[1] = novo_nome 
            arquivo.write(",".join(dados) + "\n")
        else:
            arquivo.write(linha + "\n")
    arquivo.close()
    
    print("Playlist renomeada para '" + novo_nome + "' com sucesso!")

def excluir_playlist(usuario):
    playlists = ver_playlists(usuario)
    
    if len(playlists) == 0:
        return
    
    escolha = input("Digite o número da playlist que quer excluir: ")
    
    if int(escolha) < 0 or int(escolha) >= len(playlists):
        print("Opção inválida.")
        return
    
    playlist_escolhida = playlists[int(escolha)]
    
    confirmacao = input("Tem certeza que quer excluir '" + playlist_escolhida[1] + "'? (s/n): ")
    
    if confirmacao != "s":
        print("Operação cancelada.")
        return
    
  
    arquivo = open("playlists.txt", "r")
    linhas = []
    for linha in arquivo:
        if linha.strip() != "":
            linhas.append(linha.strip())
    arquivo.close()
    

    arquivo = open("playlists.txt", "w")
    for linha in linhas:
        dados = linha.split(",")
        if not (dados[0] == usuario and dados[1] == playlist_escolhida[1]):
            arquivo.write(linha + "\n")
    arquivo.close()
    
    print("Playlist '" + playlist_escolhida[1] + "' excluída com sucesso!")

def adicionar_remover_video(usuario):
    playlists = ver_playlists(usuario)
    
    if len(playlists) == 0:
        return
    
    escolha = input("Digite o número da playlist: ")
    
    if int(escolha) < 0 or int(escolha) >= len(playlists):
        print("Opção inválida.")
        return
    
    playlist_escolhida = playlists[int(escolha)]
    
    buscar_video()  # mostra os vídeos disponíveis
    
    id_video = input("Digite o ID do vídeo: ")
    
    # verifica se o vídeo já está na playlist
    if id_video in playlist_escolhida[2:]:
        playlist_escolhida.remove(id_video)
        print("Vídeo removido da playlist!")
    else:
        playlist_escolhida.append(id_video)
        print("Vídeo adicionado na playlist!")
    
    # lê todas as playlists do arquivo
    arquivo = open("playlists.txt", "r")
    linhas = []
    for linha in arquivo:
        if linha.strip() != "":
            linhas.append(linha.strip())
    arquivo.close()
    
    # atualiza a playlist no arquivo
    arquivo = open("playlists.txt", "w")
    for linha in linhas:
        dados = linha.split(",")
        if dados[0] == usuario and dados[1] == playlist_escolhida[1]:
            arquivo.write(",".join(playlist_escolhida) + "\n")
        else:
            arquivo.write(linha + "\n")
    arquivo.close()

def ver_playlists(usuario):
    arquivo = open("playlists.txt", "r")
    playlists = []
    for linha in arquivo:
        if linha.strip() != "":
            dados = linha.strip().split(",")
            if dados[0] == usuario:
                playlists.append(dados)
    arquivo.close()
    
    if len(playlists) == 0:
        print("Você não tem nenhuma playlist.")
    else:
        print("\n=== Suas Playlists ===")
        for i, playlist in enumerate(playlists):
            print("[" + str(i) + "] " + playlist[1])
            if len(playlist) > 2:
                print("    Vídeos: " + ", ".join(playlist[2:]))
            else:
                print("    Sem vídeos.")
    
    return playlists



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
        elif opcao =="2":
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
        