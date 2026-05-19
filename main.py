# Cores ANSI para terminal
VERMELHO = '\033[31m'
VERDE = '\033[32m'
AMELO = '\033[33m'
MAGENTA = '\033[35m'
CIANO = '\033[36m'
PRETO = '\033[30m'
RESET = '\033[0m'
FUNDO_CIANO = '\033[46m'
AMARELO = '\033[1;33m'

def ler_usuarios():
    usuarios = []
    arquivo = open("usuarios.txt", "r", encoding="utf-8")
    for linha in arquivo:
        if linha.strip() != "":
            dados = linha.strip().split(",")
            usuarios.append(dados)
    arquivo.close()
    return usuarios

def cadastrar_usuario():
    nome = input("Digite seu nome de usuário: ")
    senha = input("Digite sua senha: ")
    
    # verifica se o usuário já existe
    usuarios = ler_usuarios()
    for usuario in usuarios:
        if usuario[0] == nome:
            print(f"{VERMELHO}Esse nome de usuário já está em uso!{RESET}")
            return
    
    # se chegou aqui, pode cadastrar
    arquivo = open("usuarios.txt", "a", encoding="utf-8")
    arquivo.write(nome + "," + senha + "\n")
    arquivo.close()
    
    print(f"{VERDE}Usuário cadastrado com sucesso!{RESET}")


def fazer_login():
    nome = input("Digite seu nome de usuário: ")
    
    # verifica se o usuário existe
    usuarios = ler_usuarios()
    usuario_existe = False
    for usuario in usuarios:
        if usuario[0] == nome:
            usuario_existe = True
            break
    
    if not usuario_existe:
        print(f"{VERMELHO}Usuário não encontrado!{RESET}")
        return None
    
    # se o usuário existe, fica pedindo a senha até acertar
    while True:
        senha = input("Digite sua senha: ")
        
        for usuario in usuarios:
            if usuario[0] == nome and usuario[1] == senha:
                print(f"{VERDE}Login realizado com sucesso!{RESET}")
                return nome
        
        print(f"{VERMELHO}Senha incorreta! Tente novamente.{RESET}")

def ler_videos():
    videos = []
    arquivo = open("videos.txt", "r", encoding="utf-8")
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
        print(f"{VERMELHO}Nenhum vídeo encontrado.{RESET}")
    else:
        print(f"{FUNDO_CIANO}{PRETO}\n== Resultados ==={RESET}")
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

    arquivo = open("curtidas.txt", "r", encoding="utf-8")
    curtidas = []
    for linha in arquivo:
        if linha.strip() !="":
            curtidas.append(linha.strip())
    arquivo.close()

    curtida = usuario + "," + id_video

    if curtida in curtidas:
        curtidas.remove(curtida)
        print(f"{AMARELO}Vídeo descurtido!{RESET}")
    else:
        curtidas.append(curtida)
        print(f"{MAGENTA}Vídeo curtido!{RESET}")

    arquivo = open("curtidas.txt", "w", encoding="utf-8")
    for c in curtidas:
        arquivo.write(c + "\n")
    arquivo.close()
       

def gerenciar_playlists(usuario):
    while True:
        print(f"{MAGENTA}\n=== Playlists ==={RESET}")
        print(f"{VERDE}[1]{RESET} Criar playlist")
        print(f"{VERDE}[2]{RESET} Editar nome da playlist")
        print(f"{VERDE}[3]{RESET} Excluir playlist")
        print(f"{VERDE}[4]{RESET} Adicionar/remover vídeo da playlist")
        print(f"{VERDE}[5]{RESET} Ver minhas playlists")
        print(f"{VERDE}[0]{RESET} Voltar")
        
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
            print(f"{VERMELHO}Opção inválida.{RESET}")

            

def criar_playlist(usuario):
    nome = input("Digite o nome da playlist: ")
    
    arquivo = open("playlists.txt", "r", encoding="utf-8")
    playlists = []
    for linha in arquivo:
        if linha.strip() != "":
            playlists.append(linha.strip())
    arquivo.close()
    
    for playlist in playlists:
        dados = playlist.split(",")
        if dados[0] == usuario and dados[1] == nome:
            print(f"{VERMELHO}Você já tem uma playlist com esse nome!{RESET}")
            return
    
    arquivo = open("playlists.txt", "a")
    arquivo.write(usuario + "," + nome + "\n")
    arquivo.close()
    
    print(f"{VERDE}Playlist '" + nome + "' criada com sucesso!{RESET}")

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
    
    
    arquivo = open("playlists.txt", "r",encoding="utf-8")
    linhas = []
    for linha in arquivo:
        if linha.strip() != "":
            linhas.append(linha.strip())
    arquivo.close()
    
 
    arquivo = open("playlists.txt", "w",encoding="utf-8")
    for linha in linhas:
        dados = linha.split(",")
        if dados[0] == usuario and dados[1] == playlist_escolhida[1]:
            dados[1] = novo_nome 
            arquivo.write(",".join(dados) + "\n")
        else:
            arquivo.write(linha + "\n")
    arquivo.close()
    
    print(f"{VERDE}Playlist renomeada para '" + novo_nome + "' com sucesso!{RESET}")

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
        print(f"{AMARELO}Operação cancelada.{RESET}")
        return
    
  
    arquivo = open("playlists.txt", "r",encoding="utf-8")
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
    
    print(f"{VERDE}Playlist '" + playlist_escolhida[1] + "' excluída com sucesso!{RESET}")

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
        print(f"{AMARELO}Vídeo removido da playlist!{RESET}")
    else:
        playlist_escolhida.append(id_video)
        print(f"{VERDE}Vídeo adicionado na playlist!{RESET}")
    
    # lê todas as playlists do arquivo
    arquivo = open("playlists.txt", "r",encoding="utf-8")
    linhas = []
    for linha in arquivo:
        if linha.strip() != "":
            linhas.append(linha.strip())
    arquivo.close()
    
    # atualiza a playlist no arquivo
    arquivo = open("playlists.txt", "w",encoding="utf-8")
    for linha in linhas:
        dados = linha.split(",")
        if dados[0] == usuario and dados[1] == playlist_escolhida[1]:
            arquivo.write(",".join(playlist_escolhida) + "\n")
        else:
            arquivo.write(linha + "\n")
    arquivo.close()

def ver_playlists(usuario):
    arquivo = open("playlists.txt", "r",encoding="utf-8")
    playlists = []
    for linha in arquivo:
        if linha.strip() != "":
            dados = linha.strip().split(",")
            if dados[0] == usuario:
                playlists.append(dados)
    arquivo.close()
    
    if len(playlists) == 0:
        print(f"{AMARELO}Você não tem nenhuma playlist.{RESET}")
    else:
        print(f"{FUNDO_CIANO}{PRETO}\n=== Suas Playlists ==={RESET}")
        for i, playlist in enumerate(playlists):
            print("[" + str(i) + "] " + playlist[1])
            if len(playlist) > 2:
                print("    Vídeos: " + ", ".join(playlist[2:]))
            else:
                print("    Sem vídeos.")
    
    return playlists

def ver_curtidos(usuario):
    arquivo = open("curtidas.txt", "r", encoding="utf-8")
    curtidas = []
    for linha in arquivo:
        if linha.strip() != "":
            dados = linha.strip().split(",")
            if dados[0] == usuario:
                curtidas.append(dados[1])
    arquivo.close()
    
    if len(curtidas) == 0:
        print(f"{AMARELO}Você não curtiu nenhum vídeo ainda.{RESET}")
        return
    
    videos = ler_videos()
    print(f"{FUNDO_CIANO}{PRETO}\n=== Vídeos Curtidos ==={RESET}")
    for video in videos:
        if video[0] in curtidas:
            print("ID: " + video[0])
            print("Título: " + video[1])
            print("Diretor: " + video[2])
            print("Ano: " + video[3])
            print("Gênero: " + video[4])
            print("----------")

def menu_usuario(usuario):
    while True:
        print(f"{CIANO}\n=== Bem-vindo, {usuario}! ==={RESET}")
        print(f"{VERDE}[1]{RESET} Buscar vídeo")
        print(f"{VERDE}[2]{RESET} Curtir/descurtir vídeo")
        print(f"{VERDE}[3]{RESET} Gerenciar playlists")
        print(f"{VERDE}[4]{RESET} Ver vídeos curtidos")
        print(f"{VERDE}[0]{RESET} Sair")
        
        opcao = input("\nEscolha uma opção: ")
        
        if opcao == "1":
            buscar_video()
        elif opcao == "2":
            curtir_video(usuario)
        elif opcao == "3":
            gerenciar_playlists(usuario)
        elif opcao == "4":
            ver_curtidos(usuario)
        elif opcao == "0":
            print(f"{CIANO}Saindo...{RESET}")
            break
        else:
            print(f"{VERMELHO}Opção inválida.{RESET}")

def menu_principal():
    while True:
        print(f"{FUNDO_CIANO}{PRETO}\n== FEItv =={RESET}")
        print(f"{VERDE}[1]{RESET} Cadastrar usuário")
        print(f"{VERDE}[2]{RESET} Login")
        print(f"{VERDE}[0]{RESET} Sair")
        
        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            cadastrar_usuario()
        elif opcao =="2":
            usuario = fazer_login()
            if usuario: 
                menu_usuario(usuario) 
            print(f"{CIANO}Até logo!{RESET}")
            break
        else:
            print(f"{VERMELHO}Opção inválida.{RESET}")


def criar_arquivos():
    arquivos = ["usuarios.txt", "videos.txt", "curtidas.txt", "playlists.txt"]
    
    for nome_arquivo in arquivos:
        arquivo = open(nome_arquivo, "a",encoding="utf-8")
        arquivo.close()

criar_arquivos()        
menu_principal() 
        