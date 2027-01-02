/* Yatzy con Igor · le battute di Igor. La stessa per tutti: la sceglie il numero z che arriva con l'evento. */
import{catDi,opzioni}from'./motore.js?v=1';
const B={
 entra:['Un’altra sedia, presto! Ecco {p}!','Che bello averti al tavolo, {p}!','{p} è qui! Ho lucidato i dadi apposta.'],
 avvia:['Signore e signori, e formiche di tofu: si comincia!','Un dado a testa: chi fa di più, parte!'],
 uno:['{v}! Un numero con una gran personalità.','{v}. L’ho contato due volte, è proprio {v}.','Un bel {v}, rotondo rotondo. Anzi, quadrato.','{v}! Me lo segno sulla proboscide.'],
 comincia:['Con {v} comincia {p}! Poi si gira in senso orario.','{p} fa {v} e apre le danze!'],
 pari:['Pari a quota {v}! Spareggio, che emozione.','Due {v}? I dadi si vogliono bene. Si ritira!'],
 yaz:['SEI UGUALI! Mi si è annodata la proboscide!','YAZZI! Fermi tutti, chiamo la banda!'],
 t5:['Cinque uguali! Il sesto era timido.','Cinque uguali, un quintetto! Da camera o da casinò?'],
 sco:['Uno, due, tre, quattro, cinque, sei! La so a memoria!','La scala completa! Ci salgo subito.'],
 scala:['Una scala! Di quale tonalità?','Scala! Attenzione all’ultimo gradino.'],
 t4:['Quaterna! Un quartetto d’archi perfetto.','Quattro uguali! Chi li ha invitati tutti?'],
 f33:['Tre e tre: due trii in un colpo solo!'],f24:['Quattro e due: un quartetto con due ospiti!'],
 ful:['Full! Anche la mia pancia, ma di tofu.','Un full fatto come si deve!'],
 tri:['Tre coppie! È un ballo di gala.'],
 t3:['Un tris! Le cose belle vanno a tre a tre.','Tris! Io conto fino a tre benissimo.'],
 altro:['Dadi misteriosi… mi piacciono.','Qui c’è del potenziale. Lo sento nel naso, e ne ho tanto.','Un tiro contemporaneo. Molto moderno.','Tutti diversi, tutti simpatici.','Ogni gran finale comincia così.','Io li trovo elegantissimi.','Mmm, sanno di tofu affumicato.','Ho visto scale nascere da molto meno!'],
 ultimo:['Ultimo tiro! Adesso si sceglie con calma.','I tiri sono finiti, le possibilità no!'],
 segna:['{v} punti in {c}. Scritto con la penna bella!','{p} porta a casa {v} punti!','{c}: {v}. Il mio papillon approva.','{v} per {p}! Ottima scelta.'],
 grande:['{v} punti! Mi serve una sedia.','{p}, che colpo! {v} in {c}!'],
 cento:['CENTO PUNTI! {p}, ti faccio una statua di tofu!'],
 barra:['{c} va a riposo. Anche le caselle dormono.','Una casella in meno, un pensiero in meno!','{p} barra {c}: strategia finissima.'],
 bonus:['BONUS! Cinquanta punti in più per {p}!'],
 via:['Si stringono le sedie, si continua!'],
 fine:['Partita finita! Un applauso a tutto il tavolo!','Giù i dadi, su i cappelli: è finita!'],
 ozio:['Lo sapevate? Le facce opposte fanno sempre sette.','Io tifo per tutti. È faticosissimo.','Qualcuno ha visto la mia formica di tofu?','Ho stirato il frac da solo. Si vede?','I dadi non hanno memoria. Nemmeno io.','Ogni faccia esce una volta su sei. Le ho contate.','Chi ha tempo non aspetti tempo… cioè, fate con calma.','Il verde del tavolo mi dona, vero?']};
const pesca=(L,z)=>L[z%L.length];
export function battuta(S,e){const p=S.P.find(x=>x.id===e.p),z=e.z|0;let L=B[e.k];
 if(e.k==='tiro'&&S.d){const d=S.d,k=['yaz','t5','sco','t4','f33','ful','tri','sma','smi','t3'].find(k=>opzioni(k,d).length);L=k==='smi'||k==='sma'?B.scala:k==='t4'&&opzioni('f24',d).length?B.f24:k?B[k]:e.l===0?B.ultimo:B.altro}
 if(e.k==='segna')L=e.b?B.bonus:e.v>=100?B.cento:e.v>=24?B.grande:B.segna;
 if(!L)return'';const c=e.c&&catDi(e.c);return pesca(L,z).replace(/\{p\}/g,p?p.n:'').replace(/\{v\}/g,e.v).replace(/\{c\}/g,c?c.up?'i '+c.up:c.n:'')}
export const ozio=()=>pesca(B.ozio,Math.random()*997|0);
