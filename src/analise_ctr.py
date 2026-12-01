"""Raio-X dos vídeos de um canal: impressões e cliques da thumb, quem ficou, retenção e origem das views.

Usa o token do canal que estiver em YT_REFRESH_TOKEN (o workflow escolhe: o do terror ou o do E Se Fosse Real?).
    python -m src.analise_ctr        # imprime uma linha CTR_JSON por vídeo e um RESUMO_JSON do canal no log

Para Shorts, a "taxa de cliques da thumb" só existe onde a thumb aparece (página do canal, busca, sugeridos).
No feed de Shorts o vídeo já começa tocando: lá o que conta é quem ficou (engagedViews / views).
"""
import json
from datetime import date, timedelta

from .analise import _relatorio, _tabela, _token, videos
from .util import log


def _tenta(tok, inicio, fim, metricas, **extra):
    try:
        return _tabela(_relatorio(tok, inicio, fim, metricas, **extra)), None
    except RuntimeError as e:
        return [], str(e)[:300]


def main():
    tok = _token()
    lista, canal = videos(tok)
    inicio, fim = "2026-01-01", date.today().isoformat()
    por_id = {v["id"]: v for v in lista}
    filtro = "video==" + ",".join(por_id)
    base, erro = _tenta(tok, inicio, fim, "views,engagedViews,averageViewPercentage,averageViewDuration,likes,shares,"
                        "subscribersGained,estimatedMinutesWatched", dimensions="video", filters=filtro, sort="-views",
                        maxResults=200)
    if erro:
        log(f"métricas básicas: {erro}")
    for l in base:
        por_id.get(l["video"], {}).update({k: v for k, v in l.items() if k != "video"})
    imp, erro = _tenta(tok, inicio, fim, "videoThumbnailImpressions,videoThumbnailImpressionsClickRate",
                       dimensions="video", filters=filtro, sort="-videoThumbnailImpressions", maxResults=200)
    print("IMPRESSOES_ERRO", erro or "nenhum")
    for l in imp:
        por_id.get(l["video"], {}).update({k: v for k, v in l.items() if k != "video"})
    for v in lista:
        org, e = _tenta(tok, inicio, fim, "views", dimensions="insightTrafficSourceType", filters=f"video=={v['id']}")
        v["origem"] = {o["insightTrafficSourceType"]: o["views"] for o in org}
        ret, e = _tenta(tok, inicio, fim, "audienceWatchRatio", dimensions="elapsedVideoTimeRatio", filters=f"video=={v['id']}")
        if ret:
            pts = sorted((r["elapsedVideoTimeRatio"], r["audienceWatchRatio"]) for r in ret)
            v["ret"] = {str(x): round(min(pts, key=lambda p: abs(p[0] - x))[1], 2) for x in (0.05, 0.25, 0.5, 0.9)}
        print("CTR_JSON", json.dumps(v, ensure_ascii=False))
    dia, e = _tenta(tok, (date.today() - timedelta(days=21)).isoformat(), fim, "views,subscribersGained,estimatedMinutesWatched",
                    dimensions="day", sort="day")
    print("RESUMO_JSON", json.dumps({"canal": canal["snippet"]["title"], **canal["statistics"], "por_dia": dia,
                                     "erro_dia": e}, ensure_ascii=False))


if __name__ == "__main__":
    main()
