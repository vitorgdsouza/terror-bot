"""Vídeo longo feito fora do GitHub (motor oficina3d, narrado pelo Vitor): a capa é um arquivo pronto do repositório.
Serve para a thumb reaplicada na hora da publicação ser a MESMA que o Vitor escolheu ("thumb_arquivo" do roteiro)."""
import shutil
from pathlib import Path

from .util import RAIZ


def thumb(r: dict, saida: Path) -> Path:
    shutil.copy(RAIZ / r["thumb_arquivo"], saida)
    return Path(saida)
