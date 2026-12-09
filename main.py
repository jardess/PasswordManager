import argparse
import os
import getpass
import sys
import sqlite3
from cofre import criar_cofre, abrir_cofre, adicionar_entrada, listar_entradas, remover_entrada, buscar_senha

def cmd_criar(args):
    if os.path.exists(args.caminho):
        print("O caminho ja existe")
        sys.exit(1)
    pasta = os.path.dirname(args.caminho) or "."
    if not os.path.isdir(pasta):
        print("A pasta não existe")
        sys.exit(1)

    senha = getpass.getpass(prompt="Digite a senha mestra (minimo 8 caracteres): ", echo_char="*")
    if len(senha) >= 8:
        senha_conf = getpass.getpass("Confirme sua senha: ", echo_char="*")
        if senha_conf != senha:
            print("As senhas não conferem")
            sys.exit(1)
    else:
        print("A senha é curta demais")
        sys.exit(1)
    try:
        criar_cofre(args.caminho, senha)
        print("Cofre criado")
    except FileExistsError:
        print("O cofre já existe")
        sys.exit(1)
    except sqlite3.Error:
        print("Não foi possivel criar o cofre nesse caminho")
        sys.exit(1)

def cmd_listar(args):
    chave = abrir(args.caminho)
    entradas = listar_entradas(args.caminho, chave)
    
    if len(entradas) != 0:
        for id_entrada, site, usuario in entradas:
            print(f"ID: {id_entrada} Site: {site} Usuário: {usuario}")
    else:
        print("Nenhuma entrada")

def cmd_adicionar(args):
    chave = abrir(args.caminho)
    senha = getpass.getpass("Insira a senha da entrada: ", echo_char="*")
    if not senha:
        print("A senha está vazia.")
        sys.exit(1)
    adicionar_entrada(args.caminho, chave, args.site, args.usuario, senha)
    print("Entrada adicionada")

def cmd_buscar(args):
    chave = abrir(args.caminho)
    try:
        senha = buscar_senha(args.caminho, chave, args.id)
    except ValueError:
        print("Entrada não encontrada.")
        sys.exit(1)
    print(f"Senha: {senha}")

def cmd_remover(args):
    chave = abrir(args.caminho)
    entradas = listar_entradas(args.caminho, chave)
    id_alvo = None
    for id_entrada, site, usuario in entradas:
        if id_entrada == args.id:
            id_alvo = 1
            break
    if id_alvo is None:
        print("Entrada não encontrada")
        sys.exit(1)
    else:
        conf = input(f"Apagar entrada {args.id} ({site} | {usuario})? [s/n] ")
        if conf.strip().lower() == "s":
            try:
                remover_entrada(args.caminho, args.id)
                print("Entrada removida")
            except ValueError:
                print("Entrada não encontrada")
                sys.exit(1)
        else:
            print("Operação cancelada")

def main():
    parser = argparse.ArgumentParser(description="Gerenciador de senhas")
    sub = parser.add_subparsers(dest="comando", required=True)

    p_criar = sub.add_parser("criar", help="cria um cofre novo")
    p_criar.add_argument("caminho")

    p_listar = sub.add_parser("listar", help="lista as entradas de um cofre")
    p_listar.add_argument("caminho")

    p_adicionar = sub.add_parser("adicionar", help="adiciona entradas a um cofre")
    p_adicionar.add_argument("caminho")
    p_adicionar.add_argument("site")
    p_adicionar.add_argument("usuario")

    p_buscar = sub.add_parser("buscar", help="busca uma senha")
    p_buscar.add_argument("caminho")
    p_buscar.add_argument("id", type=int)

    p_remover = sub.add_parser("remover", help="remove uma entrada")
    p_remover.add_argument("caminho")
    p_remover.add_argument("id", type=int)

    args = parser.parse_args()

    if args.comando == "criar":
        cmd_criar(args)
    elif args.comando == "listar":
        cmd_listar(args)
    elif args.comando == "adicionar":
        cmd_adicionar(args)
    elif args.comando == "buscar":
        cmd_buscar(args)
    elif args.comando == "remover":
        cmd_remover(args)


def abrir(caminho):
    if not os.path.exists(caminho):
        print("O caminho não existe")
        sys.exit(1)
    
    senha = getpass.getpass("Insira a senha mestra: ", echo_char="*")
    try:
        chave = abrir_cofre(caminho, senha)
    except ValueError:
        print("Senha incorreta")
        sys.exit(1)
    except sqlite3.Error:
        print("O arquivo não é válido")
        sys.exit(1)
    return chave

if __name__ == "__main__":
    main()