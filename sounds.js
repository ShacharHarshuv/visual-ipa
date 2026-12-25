// Shared by the main page and the practice page. Needs signs.js.
const $=i=>document.getElementById(i), M=t=>`<span class="m">${t}</span>`;
// A sign drawn from its parts, so that each part can have its own colour.
const sign=(c,cls='')=>{const g=SIGNS[c];return `<svg class="s ${cls}" viewBox="-3 -3 ${g.w+6} 56" aria-hidden="true">`+
  [...g.p].sort((a,b)=>(a[0]=='manner')-(b[0]=='manner')).map(([r,d])=>`<path class="${r}" d="${d}"/>`).join('')+(g.dot?`<circle class="dot" cx="${g.dot[0]}" cy="${g.dot[1]}" r="4.6"/>`:'')+(g.ring?`<circle class="ring" cx="${g.ring[0]}" cy="${g.ring[1]}" r="5"/>`:'')+'</svg>'};

/* ---- the sounds ---- */
const PLACE=['Lips','Lip + teeth','Tongue + teeth','Ridge','Behind ridge','Palate','Velum','Throat'];
const AT=['at the lips','with the lower lip on the upper teeth','with the tongue on the teeth','with the tongue on the ridge behind the teeth','with the tongue just behind the ridge','with the tongue on the palate','with the back of the tongue on the velum','in the throat'];
const HOW=[['Stop','cross','Air stopped'],['Nasal','curl','Air through the nose'],['Fricative','short line','Air squeezed through'],['Approximant','gap','Close, but not touching'],['Lateral','nothing added','Air around the sides of the tongue'],['Tap','short double','One quick tap'],['Trill','doubled','Trilled']];
// rows: manner; columns: place; "plain voiced", "-" for a sound IPA considers impossible
const TAB=['p b|||t d||c ɟ|k ɡ|ʔ','_ m|_ ɱ||_ n||_ ɲ|_ ŋ|-','ɸ β|f v|θ ð|s z|ʃ ʒ|ç ʝ|x ɣ|h ɦ','|_ ʋ||_ ɹ||||-','-|-||_ l||_ ʎ|_ ʟ|-','|_ ⱱ||_ ɾ|||-|-','_ ʙ|||_ r|||-|-'].map(r=>r.split('|').map(c=>c=='-'?c:c?c.split(' '):0));
// Example words. The letters between *stars* make the sound, and bold() shows them in bold.
const bold=t=>t.replace(/\*([^*]+)\*/g,'<b>$1</b>');
const EX={p:'“*p*en”',b:'“*b*ad”',t:'“*t*ea”',d:'“*d*ay”',c:'Hungarian “ku*ty*a” (dog)',ɟ:'Hungarian “*gy*ám” (guardian)',k:'“*c*at”',ɡ:'“*g*o”',ʔ:'the catch in the middle of “uh*-*oh”',m:'“*m*an”',ɱ:'“sy*m*phony”',n:'“*n*o”',ɲ:'Spanish “espa*ñ*ol”',ŋ:'“si*ng*”',ɸ:'Japanese “*f*une” (boat)',β:'Ewe “E*ʋ*e”, the name of the language',f:'“*f*an”',v:'“*v*an”',θ:'“*th*in”',ð:'“*th*is”',s:'“*s*ee”',z:'“*z*oo”',ʃ:'“*sh*e”',ʒ:'“vi*s*ion”',ç:'German “ni*ch*t” (not)',ʝ:'Greek “*γ*εια” (hi)',x:'German “Bu*ch*” (book)',ɣ:'Greek “*γ*άλα” (milk)',h:'“*h*at”',ɦ:'“a*h*ead”, for many speakers',ʋ:'Finnish “*v*au*v*a” (baby)',ɹ:'“*r*ed”',l:'“*l*eg”',ʎ:'Italian “fi*gl*io” (son)',ʟ:'Mid-Wahgi “a*gl*a*gl*e” (dizzy), from Papua New Guinea',ⱱ:'Mono “*vw*a” (send), from Congo',ɾ:'American “ci*t*y”',r:'Spanish “pe*rr*o” (dog)',ʙ:'Kele [ᵐ*ʙ*ulim] (face), from Papua New Guinea'};
const V=[['i','y','front','close'],['ɨ','ʉ','central','close'],['ɯ','u','back','close'],['ɪ','ʏ','near-front','near-close'],['','ʊ','near-back','near-close'],['e','ø','front','close-mid'],['ɘ','ɵ','central','close-mid'],['ɤ','o','back','close-mid'],['ə','','central','mid'],['ɛ','œ','front','open-mid'],['ɜ','ɞ','central','open-mid'],['ʌ','ɔ','back','open-mid'],['æ','','front','near-open'],['ɐ','','central','near-open'],['a','ɶ','front','open'],['ɑ','ɒ','back','open']];
const HT={close:'high','near-close':'fairly high','close-mid':'above the middle',mid:'in the middle','open-mid':'below the middle','near-open':'fairly low',open:'low'};
const BK={front:'at the front','near-front':'near the front',central:'in the centre','near-back':'near the back',back:'at the back'};
const SAY={};
TAB.forEach((r,m)=>r.forEach((c,p)=>{if(c&&c!='-')c.forEach((s,v)=>{if(s!='_')SAY[s]=`${HOW[m][2]} ${AT[p]}${v&&(m==0||m==2)?', voice on':''}`})}));
SAY.h='Just air through the throat';SAY.ɦ='Air through the throat, voice on';SAY.ʔ='Air stopped in the throat';SAY.g=SAY.ɡ;
SAY.m='Lips closed, air through the nose';SAY.p='Air stopped at the lips';SAY.b='Air stopped at the lips, voice on';
V.forEach(([a,b,x,h])=>[a,b].forEach((c,r)=>{if(c)SAY[c]=`Tongue ${HT[h]}, ${BK[x]}${r?'; lips rounded':''}`}));
Object.assign(SAY,{j:'A quick, weak [i]',w:'A quick, weak [u]',ɥ:'A quick, weak [y]',ɰ:'A quick, weak [ɯ]',ɚ:'[ə] with an r colour',ɝ:'[ɜ] with an r colour'});
const MK={'\u032F':'weak, so it glides','\u0303':'through the nose too','\u0325':'voice off','\u030A':'voice off','\u0329':'forms its own syllable','ː':'long','\u032A':'on the teeth','\u031A':'not released'};
const split=t=>t.normalize('NFD').replace(/c\u0327/g,'ç').match(/[ˈˌ.]|(?:[^\s\p{M}]\p{M}*[\u0361\u035C]\p{M}*)?[^\s\p{M}]\p{M}*[ːˑ˞ʰʷʲˠˤⁿˡ]*/gu)||[];
// The font puts stress on the vowel, so its cell gets it too: the first full vowel after the mark.
const parts=t=>{const o=[];let on='';for(const c of split(t)){if(c=='ˈ'||c=='ˌ'){on=c;continue}
  const core=/^[iyɨʉɯuɪʏʊeøɘɵɤoəɛœɜɞʌɔæɐaɶɑɒɚɝ]/.test(c)&&!c.includes('\u032F')||c.includes('\u0329');o.push(core?on+c:c);if(core)on=''}return o};
// The letter, and what it means in words
const about=t=>{const hit=t.length>1&&{ˈ:'stressed',ˌ:'lightly stressed'}[t[0]];if(hit)t=t.slice(1);
  const k=[...t].filter(c=>!/[\p{M}ːˑ˞ʰʷʲˠˤⁿˡ]/u.test(c)); let d;
  if(k.length>1)d=`[${k[0]}] and [${k[1]}] as one sound`; else{d=SAY[k[0]]||'Not drawn yet, so you see the IPA letter';if(SAY[k[0]])for(const c of t.slice(k[0].length))if(MK[c])d+='; '+MK[c]}
  if(hit)d+='; '+hit;
  return [t,d]};
const cell=t=>{const [l,d]=about(t);return `<div>${M(t)}<b>[${l}]</b><i>${d}</i></div>`};
// Sounds English doesn't have: the sound to start from, what to change, and what that changes in the sign.
const FROM={
c:['k','touch the palate with the middle of your tongue','Only the place shape changes'],
ɟ:['ɡ','touch the palate with the middle of your tongue','Only the place shape changes'],
ɲ:['n','touch the palate with the middle of your tongue','Only the place shape changes'],
ɸ:['p','let the air squeeze through your lips','The cross becomes a short line'],
β:['b','let the air squeeze through your lips','The cross becomes a short line'],
ç:['ʃ','raise the middle of your tongue to the palate','Only the place shape changes'],
ʝ:['ʒ','raise the middle of your tongue to the palate','Only the place shape changes'],
x:['k','let the air squeeze through','The cross becomes a short line'],
ɣ:['ɡ','let the air squeeze through','The cross becomes a short line'],
ʋ:['v','loosen your lip until the buzz stops','The short line becomes a gap'],
ʎ:['l','touch the palate with the middle of your tongue','Only the place shape changes'],
ʟ:['l','touch the velum with the back of your tongue, as for [k]','Only the place shape changes'],
ⱱ:['v','let your lip flick past your teeth just once','The short line becomes a short double'],
r:['ɾ','let your tongue keep bouncing','The short double grows to full length'],
ʙ:['b','let the air flap your lips, like “brrr”','The cross goes and the curve is doubled']};
