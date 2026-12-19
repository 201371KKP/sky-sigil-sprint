"""Sky Sigil Sprint static self-test: verifies required hooks exist in index.html."""
import pathlib,sys
html=pathlib.Path(__file__).with_name("index.html").read_text(encoding="utf-8")
required=["SKY SIGIL SPRINT","startSolo","startVersus","tapOrb","__sss","localStorage"]
missing=[r for r in required if r not in html]
if missing:
    print("FAIL missing:",missing);sys.exit(1)
print("SELF-TEST PASS: all hooks present, html bytes",len(html))
