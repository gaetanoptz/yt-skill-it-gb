#!/usr/bin/env python3
"""it_patch.py - aggiunge le parole chiave italiane a yt-script (hookscore.py + hooks.json).

Bilingue: le parole inglesi restano, quelle italiane si aggiungono. Idempotente: rilanciarlo
non duplica nulla.

    python3 it_patch.py                       # patcha ~/.claude/skills/yt-script
    python3 it_patch.py /percorso/yt-script   # patcha un'altra cartella
"""
import json, os, sys

DIR = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/.claude/skills/yt-script")
MARK = "# --- IT keywords (it_patch.py) ---"

# Blocco inserito in hookscore.py prima di PROPS: estende insiemi e regex già definiti.
# Le funzioni leggono i globali al momento della chiamata, quindi basta ridefinirli qui.
SCORER_BLOCK = MARK + r'''
FILLER |= {"praticamente","tipo","cioè","allora","dunque","proprio","davvero","molto","ciao",
           "ragazzi","benvenuti","benvenuto","oggi","video","iscriviti","canale","insomma","diciamo",
           "comunque","ecco","niente","vabbè"}
VAGUE |= {"incredibile","pazzesco","pazzesca","assurdo","assurda","enorme","segreto","segreti",
          "potente","definitivo","definitiva","migliore","rivoluzionario","rivoluzionaria",
          "sconvolgente","epico","epica","fantastico","fantastica","straordinario","bomba","top"}
CONCRETE = re.compile(CONCRETE.pattern + r"|\b\d[\d.,]*\s?(€|euro|mila|milioni?|mq|m²)|€\s?\d"
    r"|\b\d+\s?(second[oi]|minut[oi]|or[ae]|giorn[oi]|settiman[ae]|mes[ei]|ann[oi])\b", re.I)
YOU = re.compile(YOU.pattern + r"|\b(tu|ti|te|tuo|tua|tuoi|tue|voi|vi|vostro|vostra|vostri|vostre"
    r"|sei|hai|fai|puoi|devi|vuoi|stai|sai)\b", re.I)
STAKE = re.compile(STAKE.pattern + r"|\b(pers[oaie]|perdere|perdi|perdendo|sprec\w*|buttat[oi]"
    r"|mollare|molli|fallit[oa]|fallire|sbagli\w*|errore|errori|costa|costato|costo|rischi\w*"
    r"|prima|smetti|smettila|basta|mai|rovinat[oa]|multa|debiti)\b", re.I)
CURIOSITY = re.compile(CURIOSITY.pattern + r"|\b(perché|perche|come|cosa|quale|quali|finché"
    r"|ma|nessuno|quasi|tranne|motivo|davvero|segreto|nessuno ti dice|ecco cosa)\b", re.I)
_close_it = re.compile(r"\b(quindi|così che|il che significa|ecco perché)\b", re.I)
_curiosity_en = curiosity
def curiosity(t):
    return max(0, _curiosity_en(t) - (18 if _close_it.search(t) else 0))
def words(t): return re.findall(r"[a-zà-öø-ÿ0-9'%$€.]+", t.lower())

'''

# Pattern italiani per ciascuna delle 21 formule (per id).
IT = {
 "the-statistic": [r"\b\d+ (su|ogni) \d+\b", r"\b\d{1,3}(\.\d{3})+\b", r"\bper cento\b"],
 "someone-elses-result": [r"\bquest[oa] (canale|ragazz[oa]|creator|account|agenzia|impresa)\b",
     r"\b(è passat[oa]|sono passat[ie]|passat[oa]) da .* a\b",
     r"\bin (un|una|due|tre|\d+) (settiman[ae]|mes[ei]|ann[oi])\b"],
 "the-mistake": [r"\b(stai|state) (probabilmente |ancora )?(sbagliando|facendo)\b",
     r"\bl'errore (che )?(fanno |commettono )?(tutti|quasi tutti|la maggior parte)\b",
     r"\b(smetti|smettete|smettila) di\b", r"\bl'errore\b"],
 "contrarian-flip": [r"\btutti (dicono|pensano|ti dicono|credono)\b", r"\bè (completamente |in realtà )?sbagliato\b",
     r"\bnessuno (ti dice|ne parla|parla di)\b", r"\bnon è vero\b"],
 "the-reveal": [r"\bti (faccio vedere|mostro|svelo)\b", r"\becco (il|la|lo|esattamente|cosa)\b",
     r"\bsullo schermo\b"],
 "the-superlative": [r"\b(il|la|lo) (modo |metodo )?(più (veloce|facile|semplice|economico)|migliore|peggiore|unic[oa])\b",
     r"\bnumero uno\b"],
 "the-clock": [r"\b(nei prossimi|in) \d+ (second[io]|minut[io]|ore)\b", r"\balla fine (di questo|del) video\b",
     r"\bin meno di \d+\b"],
 "i-tried-it": [r"\bho (provato|passato|testato|lasciato|dato|speso)\b", r"\bper \d+ (giorni|settimane|mesi)\b",
     r"\bcosì non devi farlo tu\b"],
 "the-question": [r"^(perché|perche|come|cosa|quando|quanto|quanti|dovresti|puoi|si può|è)\b"],
 "the-before-after": [r"\bprima\b.*\bdopo\b", r"\b(questo|questa) era\b.*\b(questo|questa) è\b",
     r"\b(ero solito|una volta)\b"],
 "the-teardown": [r"\b(ho |abbiamo )?(analizzato|smontato|scomposto)\b", r"\banalisi\b",
     r"\bho preso i? ?\d+\b"],
 "the-stack": [r"\b\w+ (più|insieme a|con) \w+ (ti dà|ti danno|=)\b", r"\bcombina(re|ndo)?\b", r"\binsieme\b"],
 "the-warning": [r"\bnon (caricare|pubblicare|postare|comprare|firmare|iniziare|fare)\b",
     r"\bprima di (caricare|comprare|firmare|ristrutturare|pubblicare)\b", r"\bfermati\b", r"\battenzione\b"],
 "the-list": [r"\b(ecco|questi sono|queste sono) (i |le )?\d+\b",
     r"^(\d+|tre|cinque|sette|dieci) (cose|errori|motivi|modi|regole|segreti)\b"],
 "the-receipt": [r"\b(questo|questa) è (la|il|lo|la mia|il mio)\b", r"\bscreenshot\b", r"\b(prova|prove)\b",
     r"\b(numeri|dati) (reali|veri)\b"],
 "the-insider": [r"\b(nessuno|quasi nessuno|pochi|la maggior parte (della gente|delle persone)) (sa|sanno|apre|aprono|usa|usano|conosce)\b",
     r"\bnascost[oaie]\b", r"\bsepolt[oaie]\b"],
 "the-impossible": [r"\bsenza\b", r"\bmai\b", r"\bin un(a)? sol[oa]\b", r"\bzero\b"],
 "the-comparison": [r"\bcontro\b", r"\bqual(e)? (è|vince)\b", r"\bstess[oa] .* (tre|due) (modi|volte)\b",
     r"\bmeglio .* o\b"],
 "the-origin": [r"\bogni (video|post|progetto) .* (parte|inizia|nasce)\b", r"\btutto (è iniziato|inizia|nasce)\b",
     r"\bil (vero )?motivo\b"],
 "the-deadline": [r"\b(questa|la prossima) settimana\b", r"\b(questo|il prossimo) (mese|anno)\b",
     r"\bsta cambiando\b", r"\bnon più\b", r"\bda (oggi|gennaio|lunedì|domani)\b", r"\bdal \d+\b"],
 "the-direct-address": [r"^se (hai|sei|stai|vuoi|devi)\b", r"\bper (chi|tutti quelli che|chiunque)\b",
     r"\bproprio tu\b"],
}

def patch_scorer(path):
    src = open(path, encoding="utf-8").read()
    if MARK in src:
        return "hookscore.py: già patchato"
    anchor = "PROPS = ["
    if anchor not in src:
        sys.exit("hookscore.py: ancora 'PROPS = [' non trovata - l'upstream è cambiato, patch non applicata")
    open(path, "w", encoding="utf-8").write(src.replace(anchor, SCORER_BLOCK + anchor, 1))
    return "hookscore.py: parole chiave IT aggiunte"

def patch_formulas(path):
    d = json.load(open(path, encoding="utf-8"))
    added, missing = 0, set(IT)
    for h in d["hooks"]:
        for p in IT.get(h["id"], []):
            if p not in h["match"]:
                h["match"].append(p); added += 1
        missing.discard(h["id"])
    json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    note = f" (id non trovati upstream: {', '.join(sorted(missing))})" if missing else ""
    return f"hooks.json: {added} pattern IT aggiunti{note}"

if __name__ == "__main__":
    print(patch_scorer(os.path.join(DIR, "hookscore.py")))
    print(patch_formulas(os.path.join(DIR, "hooks.json")))
