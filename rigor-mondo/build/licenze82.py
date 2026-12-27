import html
b='/home/claude/v82/npm/'
rd=lambda p:html.escape(open(p).read())
MIT_MS="""MIT License

Copyright (c) Microsoft Corporation.

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE"""
inter=rd(b+'x_fontsource-inter-6.0.1.tgz/package/LICENSE')
ofl=rd(b+'x_fontsource-barlow-condensed-6.0.1.tgz/package/LICENSE')
h=f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Igor Soccer Stars · licenze / licences</title>
<style>body{{margin:0;background:#071632;color:#F5F7FA;font:16px/1.55 Inter,system-ui,sans-serif}}main{{max-width:760px;margin:0 auto;padding:28px 18px 60px}}a{{color:#91E51C}}h1{{font-size:28px;margin:14px 0}}h2{{font-size:20px;margin:34px 0 8px}}pre{{white-space:pre-wrap;background:#0d2452;border-radius:10px;padding:14px;font:13px/1.5 ui-monospace,monospace}}</style>
<main><a href="./">← Igor Soccer Stars</a><h1>Licenze / Licences</h1>
<p>Igor Soccer Stars usa i materiali elencati qui sotto. / Igor Soccer Stars uses the materials listed below.</p>
<h2>game-icons.net</h2><p>Simboli negli stemmi, modificati (colori, contorni, dimensioni). / Symbols in the crests, modified (colours, outlines, size).<br>Icons made by Lorc, Delapouite, Caro Asercion, Skoll, Cathelineau, DarkZaitzev, Carl Olsen, Pepijn Poolman, Faithtoken, John Redman, Willdabeast, Pierre Leducq and other contributors. Available on <a href="https://game-icons.net">https://game-icons.net</a>. Licence: <a href="https://creativecommons.org/licenses/by/3.0/">Creative Commons BY 3.0</a>.</p>
<h2>Fluent Emoji</h2><p>Simboli negli stemmi, modificati. / Symbols in the crests, modified. <a href="https://github.com/microsoft/fluentui-emoji">github.com/microsoft/fluentui-emoji</a> (<a href="https://github.com/microsoft/fluentui-emoji/blob/main/LICENSE">licence</a>). Igor Soccer Stars non è collegato a Microsoft. / Igor Soccer Stars is not affiliated with Microsoft.</p><pre>{html.escape(MIT_MS)}</pre>
<h2>PeerJS</h2><p>Collegamento tra i due giocatori online. / Connection between the two online players. <a href="https://peerjs.com">peerjs.com</a></p><pre>{rd(b+'x_peerjs-1.5.5.tgz/package/LICENSE')}</pre>
<h2>Barlow Condensed</h2><p>Carattere dei titoli. / Heading typeface. <a href="https://github.com/jpt/barlow">github.com/jpt/barlow</a></p><pre>{ofl}</pre>
<h2>Inter</h2><p>Carattere dei testi. / Text typeface. <a href="https://github.com/rsms/inter">github.com/rsms/inter</a></p><pre>{inter}</pre></main></html>"""
open('/home/claude/igortime-src/rigor-prova-t3x9/licenze.html','w').write(h)
