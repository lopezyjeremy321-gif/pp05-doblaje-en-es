import copy
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from doblaje.render import NotApproved, render, require_all_approved, ts  # noqa: E402
from doblaje.review_server import apply_change, summary  # noqa: E402
from doblaje.translate import budget, parse_json_array  # noqa: E402

BASE = {"items": [
    {"i": 0, "kind": "segment", "start": 0.0, "end": 2.0, "en": "Hi SLOOKUP", "proposed": "Hola", "es": "Hola", "approved": False, "comment": "", "log": []},
    {"i": 100, "kind": "title", "en": "", "proposed": "Título", "es": "Título", "approved": False, "comment": "", "log": []},
]}


def rv():
    return copy.deepcopy(BASE)


def test_nada_se_sintetiza_sin_aprobar_todo(tmp_path):
    r = rv()
    r["items"][0]["approved"] = True  # falta el título
    (tmp_path / "review.json").write_text(json.dumps(r), encoding="utf-8")
    with pytest.raises(NotApproved):
        render(tmp_path, tmp_path / "x.mp4", tmp_path / "bg.wav", 10)
    assert not (tmp_path / "salida").exists(), "no debe crear salida si falta una aprobación"


def test_todo_aprobado_pasa_el_candado():
    r = rv()
    for it in r["items"]:
        it["approved"] = True
    require_all_approved(r)


def test_editar_frase_aprobada_anula_aprobacion():
    r = rv()
    apply_change(r, 0, {"approved": True}, "Jeremy")
    it = apply_change(r, 0, {"es": "Hola de nuevo"}, "Jeremy")
    assert it["approved"] is False
    assert it["log"][-1]["approval_reset"] is True
    assert it["log"][-1]["by"] == "Jeremy"


def test_correccion_de_transcripcion_queda_registrada():
    r = rv()
    it = apply_change(r, 0, {"en": "Hi XLOOKUP"}, "Jeremy")
    assert it["en"] == "Hi XLOOKUP" and it["en_asr"] == "Hi SLOOKUP"
    assert summary(r)["en_fixed"] == 1


def test_texto_vacio_rechazado():
    with pytest.raises(ValueError):
        apply_change(rv(), 0, {"es": "   "}, "Jeremy")


def test_cambio_sin_efecto_no_ensucia_bitacora():
    r = rv()
    it = apply_change(r, 0, {"es": "Hola", "comment": ""}, "Jeremy")
    assert it["log"] == []


def test_item_inexistente():
    with pytest.raises(KeyError):
        apply_change(rv(), 7, {"approved": True}, "Jeremy")


def test_presupuesto_de_caracteres():
    assert budget({"start": 0.0, "end": 3.0}, 4.6) == 67  # 4,5 s × 15 = 67,5 → 67
    assert budget({"start": 0.0, "end": 0.5}, 0.6) == 20  # mínimo


def test_json_de_respuesta():
    assert parse_json_array('Aquí va:\n[{"i": 0, "es": "Hola"}]') == [{"i": 0, "es": "Hola"}]
    with pytest.raises(ValueError):
        parse_json_array("sin json")


def test_desfase_y_terminologia():
    from doblaje.metrics import glossary_hits, onset_errors
    cues = [(1.0, 3.0, "a"), (5.0, 6.0, "b")]
    words = [{"start": 1.12}, {"start": 1.5}, {"start": 5.04}]
    assert onset_errors(cues, words) == [120, 40]
    assert glossary_hits("Usa BUSCARX, no buscarv", ["BUSCARX", "BUSCARV", "#N/D"]) == 2


def test_marcas_de_tiempo_srt_vtt():
    assert ts(61.25, ",") == "00:01:01,250"
    assert ts(3725.5, ".") == "01:02:05.500"


def test_version_cruda_no_toca_la_entrega(tmp_path):
    from doblaje.render import render as r
    (tmp_path / "review.json").write_text(json.dumps(rv()), encoding="utf-8")
    with pytest.raises(ValueError):
        r(tmp_path, tmp_path / "x.mp4", tmp_path / "bg.wav", 10, version="otra")
    assert not (tmp_path / "salida").exists()


def test_pronunciacion_solo_para_la_voz():
    from doblaje.render import spoken
    pr = {"BUSCARX": "buscar equis", "BUSCARV": "buscar uve", "#N/D": "numeral ene barra de"}
    assert spoken("Cambia BUSCARV por BUSCARX y evita el error #N/D.", pr) == "Cambia buscar uve por buscar equis y evita el error numeral ene barra de."
    assert spoken("BUSCARXL", pr) == "BUSCARXL"  # no toca palabras más largas
