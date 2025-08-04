# Dokumentace k IDOS Web Testům
Tento Python projekt obsahuje automatizované testy pro web idos.cz pomocí Playwright a Pytest.

---

## Co skript dělá
Spustí prohlížeč (Chromium a Firefox) a otevře stránku IDOS.

Ověří:

že cookie banner zmizí po kliknutí na Souhlasím,

že hlavní menu obsahuje všechny očekávané položky,

že je možné vyhledat spojení mezi vybranými městy.

---

## Instalace potřebných knihoven
Před spuštěním je nutné vytvořit virtuální prostředí  a nainstalovat požadované knihovny pomocí `requirements.txt`.

### Postup:
Ujistěte se, že máte nainstalovaný Python 3.8 nebo novější.
Vytvořte a aktivujte virtuální prostředí:

```
python -m venv .venv
.venv\Scripts\Activate.ps1
```

V terminálu spusťte:

```
pip install -r requirements.txt
```

---

## Jak testy spustit
Testy se spouštějí z příkazové řádky bez argumentů:

```
pytest -v
```
