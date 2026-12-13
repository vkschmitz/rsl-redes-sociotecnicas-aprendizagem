from pathlib import Path
from rsl_research_toolkit.importadores import importar_ris

def test_importar_ris_basico(tmp_path: Path):
    arquivo = tmp_path / "exemplo.ris"
    arquivo.write_text(
        "TY  - JOUR\nTI  - Redes sociotécnicas e aprendizagem\nAU  - Silva, Maria\nPY  - 2024\nDO  - 10.1234/teste\nER  - \n",
        encoding="utf-8",
    )
    registros = importar_ris(arquivo, "Scopus")
    assert len(registros) == 1
    assert registros[0]["titulo"] == "Redes sociotécnicas e aprendizagem"
    assert registros[0]["doi"] == "10.1234/teste"
