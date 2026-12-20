# yt-skill-it-gb

Parole chiave italiane per la skill `yt-script` di
[youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill).

`it_patch.py` aggiunge a `hookscore.py` e `hooks.json` le parole e i pattern italiani, lasciando
quelli inglesi: lo scorer degli hook diventa bilingue. È idempotente e si ferma con un avviso se
l'upstream cambia il punto in cui si aggancia.

Con il plugin `youtube-agent` (installato da `/plugin install youtube-agent@youtube-agent-skill`)
la skill sta nella cache dei plugin, in una cartella che cambia con la versione:

```bash
for d in ~/.claude/plugins/cache/youtube-agent-skill/youtube-agent/*/skills/yt-script; do
  python3 it_patch.py "$d"
done
```

Se invece le skill sono copiate a mano in `~/.claude/skills/`, basta:

```bash
python3 it_patch.py                       # patcha ~/.claude/skills/yt-script
python3 it_patch.py /percorso/yt-script   # patcha un'altra cartella
```

Lo script di setup dell'ambiente cloud installa il plugin e subito dopo applica la patch alla sua
cartella con il ciclo qui sopra. Un aggiornamento del plugin riporta i file originali: rilancia la
patch dopo ogni `claude plugin update`.
