from cofre import criar_cofre, abrir_cofre, adicionar_entrada, listar_entradas, remover_entrada, buscar_senha
import pytest

def test_remover_entrada_existente(tmp_path):
    caminho = tmp_path / "cofre.db"
    criar_cofre(caminho, "senhateste")
    chave = abrir_cofre(caminho, "senhateste")
    adicionar_entrada(caminho, chave, "site.com", "usuario", "senha123")

    id_entrada = listar_entradas(caminho, chave)[0][0]

    remover_entrada(caminho, id_entrada)
    assert len(listar_entradas(caminho, chave)) == 0
    
def test_remover_entrada_inexistente(tmp_path):
    caminho = tmp_path / "cofre.db"
    criar_cofre(caminho, "senhateste")

    with pytest.raises(ValueError):
        remover_entrada(caminho, 312312)

def test_buscar_senha_correta(tmp_path):
    caminho = tmp_path / "cofre.db"
    criar_cofre(caminho, "senhateste")
    chave = abrir_cofre(caminho, "senhateste")
    adicionar_entrada(caminho, chave, "site.com", "usuario", "senha123")
    id_entrada = listar_entradas(caminho, chave)[0][0]
    assert (buscar_senha(caminho, chave, id_entrada)) == "senha123"