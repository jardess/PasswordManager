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

    senha = getpass.getpass(prompt="Digite sua senha (minimo 8 caracteres): ", echo_char="*")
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

def main():
    parser = argparse.ArgumentParser(description="Gerenciador de senhas")
    sub = parser.add_subparsers(dest="comando", required=True)

    p_criar = sub.add_parser("criar", help="cria um cofre novo")
    p_criar.add_argument("caminho")

    args = parser.parse_args()

    if args.comando == "criar":
        cmd_criar(args)


def abrir(caminho):
    if not os.path.exists(caminho):
        print("O caminho não existe")
        sys.exit(1)
    
    senha = getpass.getpass("Insira sua senha: ", echo_char="*")
    try:
        chave = abrir_cofre(caminho, senha)
    except ValueError:
        print("Senha incorreta")
        sys.exit(1)
    except sqlite3.Error:
        print("O arquivo não é valido")
        sys.exit(1)
    return chave

if __name__ == "__main__":
    main()