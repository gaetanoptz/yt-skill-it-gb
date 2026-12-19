# yt-skill-it-gb

Parole chiave italiane per la skill `yt-script` di
[youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill).

`it_patch.py` aggiunge a `hookscore.py` e `hooks.json` le parole e i pattern italiani, lasciando
quelli inglesi: lo scorer degli hook diventa bilingue. È idempotente e si ferma con un avviso se
l'upstream cambia il punto in cui si aggancia.

```bash
python3 it_patch.py                       # patcha ~/.claude/skills/yt-script
python3 it_patch.py /percorso/yt-script   # patcha un'altra cartella
```

Lo script di setup dell'ambiente cloud lo applica dopo aver installato le skill `yt-*`.
