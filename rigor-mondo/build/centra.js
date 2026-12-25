
/* ============================================================
   EXTRA 79E — TESTI AL CENTRO dentro ai riquadri. Restano allineate a colonne solo le tabelle
   ============================================================ */
document.head.insertAdjacentHTML('beforeend',`<style>
.ov2 .card2,.ov2 .card2 h3,.ov2 .card2 h4,.ov2 .card2 p,.ov2 .card2 .muted2,.ov2 .card2 .ol,.ov2 .card2 label,#cfgC .orow,.hTac,#carW .cbtn,#carW .cbtn small,#carW .grid button,.lg label,.lg p{text-align:center!important}
.ov2 .card2 .chips,.ov2 .card2 .row,#cfgC .step,.ov2 .card2 .seg{justify-content:center}.ov2 .card2 .step{margin-left:auto;margin-right:auto}.ov2 .card2 input:not([type=range]):not([type=checkbox]),.lg input{text-align:center}
#carW header{display:flex;align-items:center;gap:12px;position:relative;min-height:76px}#carW header>:nth-child(2){position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);text-align:center;width:max-content;max-width:calc(100% - 330px)}#carW header>:nth-child(3){margin:0 0 0 auto!important}#carW header>.money{text-align:center;margin-left:14px!important}#carC .fpos{justify-content:center!important}#carW header .wkchip{display:inline-block}
@media(max-width:760px){#carW header{display:grid;grid-template-columns:auto minmax(0,1fr) auto}#carW header>:nth-child(2){position:static;transform:none;width:auto;max-width:none}#carW header>.cfl{display:none}}
#carW nav{justify-content:center}#cfgC h3{justify-content:center}
.ohead{justify-content:center;position:relative}.ohead .bk{position:absolute;left:0;top:50%;transform:translateY(-50%)}.ohead h3,.ohead small{text-align:center!important}
@media(max-width:560px){.ohead{padding-left:92px;justify-content:flex-start}}
#carW .grid button .row{justify-content:center}
</style>`);
document.head.insertAdjacentHTML('beforeend',`<style>#carC .box .row,#carC .box div:has(>button[data-ab]),#carC .box>div[style*=flex]{justify-content:center!important;flex-wrap:wrap}#carC .box>.row .muted,#carC .box>.row>div{text-align:center}#carC .adpad{margin-left:auto;margin-right:auto}</style>`);
