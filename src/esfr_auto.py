"""Reserva do agendamento do E Se Fosse Real? que não depende do Claude: roda no cron do GitHub e, se a faixa
desta hora (12h17, 16h17 ou 20h17 de Brasília) ainda não tem vídeo agendado, imprime o horário a agendar.
Conta quantos vídeos do dia (em Brasília) já estão em `postados`; se forem menos que as faixas até agora, falta esta.
Saída: o horário UTC (AAAA-MM-DDTHH:MM:00Z) ou nada."""
import json, time
from datetime import datetime, timedelta, timezone

BR = timezone(timedelta(hours=-3))
FAIXAS = [(12, 17), (16, 17), (20, 17)]


def main() -> None:
    agora = datetime.now(BR)
    f = json.load(open("data/fila_esfr.json", encoding="utf-8"))
    if not any(it.get("aprovado") is True for it in f.get("itens", [])):   # só sai o que o Vitor aprovou (26/12)
        return
    hoje = agora.date()
    do_dia = 0
    for it in f["postados"]:
        try:
            t = datetime.strptime(str(it.get("postado_em", ""))[:16], "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc)
        except ValueError:
            continue
        if t.astimezone(BR).date() == hoje:
            do_dia += 1
    # Agenda ADIANTADO (o GitHub atrasa ou pula crons, e a rotina do Claude pode bater no limite, como em 18/12):
    # a próxima faixa ainda sem vídeo, se ela sai nas próximas 6 h. Faixa que já passou há mais de 1 h fica sem vídeo.
    for i in range(do_dia, len(FAIXAS)):
        h, m = FAIXAS[i]
        alvo = agora.replace(hour=h, minute=m, second=0, microsecond=0)
        if alvo < agora - timedelta(hours=1):
            continue
        if alvo > agora + timedelta(hours=6):
            return
        break
    else:
        return
    alvo = max(alvo, agora + timedelta(minutes=12))
    if alvo.date() != hoje or alvo.hour >= 23:
        return
    print(alvo.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:00Z"))


if __name__ == "__main__":
    main()
