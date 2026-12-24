"""Lista os comentários de um ou mais vídeos, do mais curtido para o menos (para a parte 2 das batalhas).

    python -m src.comentarios <id>[,<id>...]
Só imprime texto, curtidas e se é do dono do canal. Nunca o nome de quem comentou.
"""
import json
import sys

from .analise import DATA, _get, _token


def listar(vid: str, tok: str) -> list[dict]:
    saida, pagina = [], None
    while True:
        r = _get(f"{DATA}/commentThreads", tok, part="snippet,replies", videoId=vid, maxResults=100, textFormat="plainText",
                 **({"pageToken": pagina} if pagina else {}))
        for it in r.get("items", []):
            dono = it["snippet"].get("channelId")
            todos = [(0, it["snippet"]["topLevelComment"])] + [(1, x) for x in (it.get("replies") or {}).get("comments", [])]
            for resp, c in todos:
                s = c["snippet"]
                saida.append({"curtidas": s.get("likeCount", 0), "resposta": bool(resp), "em": s.get("publishedAt"),
                              "dono": (s.get("authorChannelId") or {}).get("value") == dono, "texto": s["textDisplay"]})
        pagina = r.get("nextPageToken")
        if not pagina:
            return sorted(saida, key=lambda c: -c["curtidas"])


if __name__ == "__main__":
    tok = _token()
    for vid in sys.argv[1].replace(" ", ",").split(","):
        if vid:
            for c in listar(vid, tok):
                print("COMENTARIO", vid, json.dumps(c, ensure_ascii=False))
