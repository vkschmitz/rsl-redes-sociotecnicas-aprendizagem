from rsl_research_toolkit.modelos import normalizar_doi, normalizar_titulo
from rsl_research_toolkit.processamento import preparar_registros, identificar_duplicidades

def test_normalizar_doi():
    assert normalizar_doi("https://doi.org/10.1234/ABC.") == "10.1234/abc"

def test_normalizar_titulo():
    assert normalizar_titulo(" Redes Sociotécnicas: Aprendizagem ") == "redes sociotecnicas aprendizagem"

def test_duplicidade_por_doi():
    registros = [
        {"titulo": "Artigo A", "doi": "10.1234/a", "autores": "Autor Um"},
        {"titulo": "Artigo A — versão", "doi": "https://doi.org/10.1234/a", "autores": "Autor Um"},
    ]
    quadro = preparar_registros(registros)
    _, pares = identificar_duplicidades(quadro)
    assert len(pares) == 1
    assert pares.iloc[0]["regra"] == "doi_exato"
