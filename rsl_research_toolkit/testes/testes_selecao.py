from pathlib import Path
import yaml
import pytest

from rsl_research_toolkit.execucao import carregar_consultas, selecionar_fontes, validar_configuracoes


def _gravar_yaml(caminho: Path, conteudo: dict):
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(yaml.safe_dump(conteudo, allow_unicode=True), encoding="utf-8")


def test_carregar_todos_os_yaml_da_pasta(tmp_path: Path):
    pasta = tmp_path / "consultas"
    _gravar_yaml(pasta / "02_b.yaml", {"consultas": [{"id": "B", "expressao_logica": "b"}]})
    _gravar_yaml(pasta / "01_a.yaml", {"consultas": [{"id": "A", "expressao_logica": "a"}]})
    selecao = tmp_path / "selecao.yaml"
    _gravar_yaml(selecao, {"execucao": {"consultas": {
        "modo": "todas_da_pasta", "pasta": str(pasta), "incluir_subpastas": False
    }}})
    consultas, arquivos = carregar_consultas(str(selecao))
    assert [item["id"] for item in consultas] == ["A", "B"]
    assert len(arquivos) == 2


def test_carregar_somente_arquivos_escolhidos(tmp_path: Path):
    pasta = tmp_path / "consultas"
    _gravar_yaml(pasta / "a.yaml", {"consultas": [{"id": "A", "expressao_logica": "a"}]})
    _gravar_yaml(pasta / "b.yaml", {"consultas": [{"id": "B", "expressao_logica": "b"}]})
    selecao = tmp_path / "selecao.yaml"
    _gravar_yaml(selecao, {"execucao": {"consultas": {
        "modo": "arquivos_selecionados", "pasta": str(pasta),
        "arquivos_selecionados": ["b.yaml"]
    }}})
    consultas, arquivos = carregar_consultas(str(selecao))
    assert [item["id"] for item in consultas] == ["B"]
    assert len(arquivos) == 1


def test_arquivo_selecionado_inexistente_interrompe(tmp_path: Path):
    pasta = tmp_path / "consultas"
    pasta.mkdir()
    selecao = tmp_path / "selecao.yaml"
    _gravar_yaml(selecao, {"execucao": {"consultas": {
        "modo": "arquivos_selecionados", "pasta": str(pasta),
        "arquivos_selecionados": ["nao_existe.yaml"]
    }}})
    with pytest.raises(FileNotFoundError):
        carregar_consultas(str(selecao))


def test_fonte_sem_conector_direto_e_recusada(tmp_path: Path):
    fontes = tmp_path / "fontes.yaml"
    selecao = tmp_path / "selecao.yaml"
    _gravar_yaml(fontes, {"fontes": {
        "openalex": {"habilitada": True},
        "eric": {"habilitada": True},
        "scopus": {"habilitada": True}
    }})
    _gravar_yaml(selecao, {"execucao": {"fontes": {
        "modo": "selecionadas", "selecionadas": ["scopus"]
    }}})
    with pytest.raises(ValueError, match="RIS/CSV"):
        selecionar_fontes(str(fontes), str(selecao))


def test_validacao_padrao_da_selecao(tmp_path: Path):
    pasta = tmp_path / "consultas"
    _gravar_yaml(pasta / "a.yaml", {"consultas": [{
        "id": "A", "expressao_logica": "consulta", "termos_openalex": "consulta", "termos_eric": "consulta"
    }]})
    fontes = tmp_path / "fontes.yaml"
    selecao = tmp_path / "selecao.yaml"
    _gravar_yaml(fontes, {"fontes": {
        "openalex": {"habilitada": True},
        "eric": {"habilitada": True}
    }})
    _gravar_yaml(selecao, {"execucao": {
        "consultas": {"modo": "todas_da_pasta", "pasta": str(pasta)},
        "fontes": {"modo": "selecionadas", "selecionadas": ["openalex", "eric"]}
    }})
    assert validar_configuracoes(caminho_fontes=str(fontes), caminho_selecao=str(selecao)) == []
