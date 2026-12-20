"""Transcreve uma reunião com faster-whisper large-v3 em duas passagens (áudio original e normalizado).

Mesmo procedimento das reuniões da quali (quali/reuniao_2026-11-1x), com o vocabulário do trabalho
atual no prompt inicial.

Uso (o ambiente conda "voz" tem faster-whisper, mas falha por falta da libcublas.so.12; o venv
~/.venvs/whisper traz as bibliotecas CUDA 12, que precisam ir para o LD_LIBRARY_PATH; para
recriá-lo: python -m venv ~/.venvs/whisper && ~/.venvs/whisper/bin/pip install faster-whisper
nvidia-cublas-cu12 "nvidia-cudnn-cu12==9.*" nvidia-cuda-nvrtc-cu12):
    V=~/.venvs/whisper; N=$V/lib/python3.13/site-packages/nvidia
    LD_LIBRARY_PATH=$N/cublas/lib:$N/cudnn/lib:$N/cuda_nvrtc/lib $V/bin/python \
        transcrever_reuniao.py <audio> <pasta_saida>
O modelo large-v3 já está no cache do Hugging Face; 39 min de áudio levam cerca de 8 min na GPU.

Saídas: passe1_audio_original.{txt,json}, passe2_audio_normalizado.{txt,json} e transcricao.md
(passe 1, com palavras de baixa confiança marcadas com [?]).
"""
import json
import os
import subprocess
import sys

import numpy as np

from faster_whisper import WhisperModel

audio, saida = sys.argv[1], sys.argv[2]
os.makedirs(saida, exist_ok=True)

PROMPT = ("Reunião de orientação de mestrado sobre quantificação. Termos: quantificação, quantificador, "
          "prevalência, prevalências, calibração, calibrar, calibrado, normalização, normalizar, regressão "
          "isotônica, multiclasse, binário, simplex, soma um, batch, batches, escores, scores, regressor, "
          "Firat, Isabella, QCal, QuantCal, Lorena, Maletzke, Willian, Hopkins, King, Friedman, Forman, "
          "Saerens, CC, PCC, ACC, PACC, EMQ, EM, DyS, HDy, HDx, FM, MS, MM, KDEy, mlquantify, QuaPy, UPP, "
          "APP, MRQ, metacaracterísticas, dataset, datasets, dissertação.")


def hms(t):
    t = int(round(t))
    return f"{t // 3600:02d}:{t % 3600 // 60:02d}:{t % 60:02d}"


def carregar(caminho, filtro=None):
    """Decodifica com o ffmpeg para 16 kHz mono float32 (evita a incompatibilidade do PyAV)."""
    cmd = ["ffmpeg", "-loglevel", "error", "-i", caminho, "-ac", "1", "-ar", "16000"]
    if filtro:
        cmd += ["-af", filtro]
    cmd += ["-f", "s16le", "-"]
    raw = subprocess.run(cmd, check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0


def transcrever(modelo, caminho, vad):
    segs, info = modelo.transcribe(caminho, language="pt", beam_size=5, vad_filter=True, vad_parameters=vad,
                                   word_timestamps=True, condition_on_previous_text=False,
                                   initial_prompt=PROMPT)
    out = []
    for s in segs:
        out.append(dict(inicio=s.start, fim=s.end, texto=s.text.strip(), avg_logprob=s.avg_logprob,
                        no_speech_prob=s.no_speech_prob,
                        palavras=[dict(p=w.word, ini=w.start, fim=w.end, prob=w.probability) for w in (s.words or [])]))
    return out, info.duration


def salvar(segs, nome):
    with open(os.path.join(saida, nome + ".json"), "w", encoding="utf-8") as f:
        json.dump(segs, f, ensure_ascii=False, indent=1)
    with open(os.path.join(saida, nome + ".txt"), "w", encoding="utf-8") as f:
        for s in segs:
            f.write(f"[{hms(s['inicio'])} → {hms(s['fim'])}] {s['texto']}\n")


modelo = WhisperModel("large-v3", device="cuda", compute_type="float16")

# passe 1: áudio original
p1, dur = transcrever(modelo, carregar(audio), dict(min_silence_duration_ms=500))
salvar(p1, "passe1_audio_original")
print(f"passe 1 pronto: {len(p1)} segmentos", flush=True)

# passe 2: áudio com volume normalizado e faixa de voz, VAD mais sensível (fala baixa ou distante)
norm = carregar(audio, "highpass=f=80,lowpass=f=7600,loudnorm=I=-18:TP=-2:LRA=11")
p2, _ = transcrever(modelo, norm, dict(min_silence_duration_ms=400, threshold=0.35))
salvar(p2, "passe2_audio_normalizado")

# transcricao.md: passe 1 em parágrafos de ~1 min, com [?] nas palavras de confiança < 40%
md = ["# Reunião de orientação — transcrição automática", "",
      f"Áudio: `{os.path.basename(audio)}` ({hms(dur)}).", "",
      "- Whisper large-v3 (faster-whisper, GPU), em português, busca em feixe 5, vocabulário do trabalho no "
      "prompt inicial; duas passagens: áudio original (`passe1`) e áudio normalizado com VAD mais sensível "
      "(`passe2`), para conferir trechos de fala baixa.",
      "- `palavra[?]` marca palavra reconhecida com confiança abaixo de 40%. O Whisper não separa falantes.",
      "- Texto não corrigido à mão.", "", "## Transcrição (passe 1)", ""]
par, ini = [], None
for s in p1:
    if ini is None:
        ini = s["inicio"]
    txt = "".join((w["p"].rstrip() + "[?]" + (" " if w["p"].endswith(" ") else "")) if w["prob"] < 0.4 else w["p"]
                  for w in s["palavras"]).strip() or s["texto"]
    par.append(txt)
    if s["fim"] - ini >= 60:
        md += [f"**[{hms(ini)}]** " + " ".join(par), ""]
        par, ini = [], None
if par:
    md += [f"**[{hms(ini)}]** " + " ".join(par), ""]
with open(os.path.join(saida, "transcricao.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(md))
print(f"duração {hms(dur)}; passe 1: {len(p1)} segmentos; passe 2: {len(p2)} segmentos")
