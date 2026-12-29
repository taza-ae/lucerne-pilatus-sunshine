(() => {
  'use strict';
  const $=id=>document.getElementById(id);
  const all=q=>Array.from(document.querySelectorAll(q));
  const text=(id,s)=>{$(id).textContent=s};
  const val=id=>$(id).value;
  const langOfUrl=()=>new URL(location.href).searchParams.get('lang');
  const format=(s,values)=>s.replace(/\{([A-Z])\}/g,(_,k)=>values[k]);
  const elapsed=(a,b)=>(Date.parse(a)-Date.parse(b))/86400000;
  let lang,words,number,dateFormat,selected=[],active='2025-12-25';
  let cap,hours,firstColumn,secondColumn;
  const stamp=iso=>dateFormat.format(new Date(iso+'T00:00:00Z'));
  const choice=r=>r[firstColumn]<=cap;
  const match=r=>choice(r)&&r[secondColumn]>=hours*60;
  const pct=(n,total)=>number.format(100*n/total)+'%';

  function compare() {
    cap=Number(val('cap'));
    hours=Number(val('hours'));
    const first=val('first'),second=first==='luz'?'pil':'luz';
    firstColumn=first==='luz'?2:3;
    secondColumn=5-firstColumn;
    const period=val('period');
    const rows=series.filter(r=>period==='all'||String(r[1])===period||'m'+r[0].slice(5,7)===period);
    const accepted=rows.filter(choice),both=accepted.filter(match);
    const total=accepted.length,n=both.length;
    const zero=accepted.filter(r=>r[secondColumn]===0).length;
    text('second',words[second]);
    text('numbers',format(words.out,{N:rows.length,A:total,B:words[second]}));
    text('hl',format(words.hours,{H:hours}));
    const counts=[zero,total-zero-n,n];
    ['none','middle','yes'].forEach((id,i)=>text(id,counts[i]));
    ['zeroPct','middlePct','yesPct'].forEach((id,i)=>text(id,pct(counts[i],total)));
    all('#stack i').forEach((el,i)=>el.style.width=(counts[i]*100/total)+'%');
    let length=0,longest=0,start='',end='',last='',begin='';
    for (const row of both) {
      if (last && elapsed(row[0],last)===1) ++length;
      else {length=1;begin=row[0]}
      last=row[0];
      if (length>longest) {longest=length;start=begin;end=last}
    }
    const span=longest>1?' · '+stamp(start)+' – '+stamp(end):'';
    text('run',n?words.longest+' · '+longest+span:words.noRun);
    const mode=val('subset');
    selected=mode==='both'?both:mode==='one'?accepted:rows;
    const opts=selected.map(r=>new Option(stamp(r[0]),r[0]));
    $('date').replaceChildren(...opts);
    if (selected.some(r=>r[0]===active)) $('date').value=active;
    text('howmany',words.days+' · '+selected.length);
    const empty=!selected.length;
    $('date').disabled=$('download').disabled=empty;
    $('noMatch').hidden=!empty;
    $('dayResult').hidden=empty;
    daily();
  }

  const params=['period','first','cap','hours','subset'];
  function quickLink() {
    const u=new URL(location.href);
    u.search='';
    if(lang!=='en') u.searchParams.set('lang',lang);
    for(const key of params) u.searchParams.set(key,val(key));
    if (val('date')) u.searchParams.set('date',val('date'));
    u.hash='compare';
    $('direct').href=u.href;
  }
  function daily() {
    const i=$('date').selectedIndex;
    $('prev').disabled=i<=0;
    $('next').disabled=i<0||i>=selected.length-1;
    quickLink();
    if (i<0) return;
    const [iso,y,a,b,ap,bp]=selected[i];
    active=iso;
    text('luzTime',a+' min');
    text('pilTime',b+' min');
    text('luzShare',ap+'%');
    text('pilShare',bp+'%');
    text('diff',(b>a?'+':'')+(b-a));
  }

  function download() {
    const header='date,winter_start,luz_min,pil_min,pil_minus_luz_min,luz_reported_pct,pil_reported_pct,both_zero,luz_zero_pil_6h,pil_zero_luz_6h,source,period,station,cap_min,other_hours,rule_met';
    const body=selected.map(r=>{
      const [iso,y,a,b,ap,bp]=r;
      return [iso,y,a,b,b-a,ap,bp,+(a===0&&b===0),+(a===0&&b>=360),+(b===0&&a>=360),
              'Source: MeteoSwiss',val('period'),val('first'),cap,hours,+match(r)].join(',');
    });
    const url=URL.createObjectURL(new Blob([[header,...body,''].join('\r\n')],{type:'text/csv;charset=utf-8'}));
    const a=document.createElement('a');
    a.href=url;
    a.download=['Taza','SwissMetNet',val('period'),val('first'),cap+'min',hours+'h',val('subset')].join('-')+'.csv';
    document.body.appendChild(a);a.click();a.remove();
    setTimeout(()=>URL.revokeObjectURL(url),5000);
  }

  function profile() {
    const i=Number(val('track'));
    const [metres,x,y,z]=points[i];
    const distance=(metres/1000).toLocaleString(lang,{minimumFractionDigits:2,maximumFractionDigits:2})+' km';
    const height=Math.round(z).toLocaleString(lang)+' m';
    $('marker').setAttribute('transform','translate('+x+' '+y+')');
    $('pin').setAttribute('d','M'+i*4+' 0V220');
    text('distance',distance);
    text('elevation',height);
    $('track').setAttribute('aria-valuetext',distance+' · '+words.height+' '+height);
  }

  function localize(code) {
    lang=['fr','de','en'].includes(code)?code:'en';
    words=translations[lang];
    number=new Intl.NumberFormat(lang,{maximumFractionDigits:1});
    dateFormat=new Intl.DateTimeFormat(lang==='en'?'en-GB':lang+'-CH',{day:'numeric',month:'short',year:'numeric',timeZone:'UTC'});
    document.documentElement.lang=lang;
    document.title=words.title+' | Taza Research';
    document.querySelector('meta[name="description"]').content=words.dek;
    all('[data-t]').forEach(el=>{el.textContent=words[el.dataset.t]});
    all('[data-mast-lang]').forEach(el=>{el.hidden=el.dataset.mastLang!==lang});
    all('#langs a').forEach(el=>{
      if (el.lang===lang) el.setAttribute('aria-current','page');
      else el.removeAttribute('aria-current');
    });
    const src=lang==='en'?'main.png':'main-'+lang+'.png';
    $('mainGraphic').alt=words.mainAlt;
    $('mainGraphic').src=src;
    $('photo').href=src;
    $('mapGraphic').alt=words.mapAlt;
    $('terrain').setAttribute('aria-label',words.mapAlt);
    $('profile').setAttribute('aria-label',words.profileNote);
    compare();profile();
  }
  all('#langs a').forEach(el=>el.addEventListener('click',e=>{
    if (e.ctrlKey||e.metaKey||e.shiftKey||e.altKey||e.button!==0) return;
    e.preventDefault();
    const u=new URL(location.href);
    if (params.some(k=>u.searchParams.has(k))){
      for(const key of params) u.searchParams.set(key,val(key));
      if(val('date'))u.searchParams.set('date',val('date'));else u.searchParams.delete('date');
    }
    if(el.lang==='en') u.searchParams.delete('lang');else u.searchParams.set('lang',el.lang);
    if(u.href!==location.href) history.pushState({},'',u.href);
    localize(el.lang);
  }));
  addEventListener('popstate',()=>localize(langOfUrl()));
  for(const key of params) $(key).addEventListener('change',compare);
  $('date').addEventListener('change',daily);
  for(const id of ['next','prev']) $(id).addEventListener('click',()=>{
    $('date').selectedIndex+=id==='prev'?-1:1;
    daily();
  });
  $('reset').addEventListener('click',()=>{
    $('period').value='all';$('first').value='luz';$('cap').value='0';$('hours').value='6';$('subset').value='both';
    active='2025-12-25';
    compare();
  });
  $('download').addEventListener('click',download);
  all('[data-day]').forEach(a=>a.addEventListener('click',()=>{
    $('period').value='all';$('subset').value='any';
    active=a.dataset.day;compare();
  }));
  $('track').addEventListener('input',profile);
  $('profile').addEventListener('click',e=>{
    const rect=$('profile').getBoundingClientRect();
    $('track').value=Math.round((e.clientX-rect.left)/rect.width*250);
    profile();
  });

  const q=new URL(location.href).searchParams;
  for (const key of params) {
    const v=q.get(key);
    if (v!==null && [...$(key).options].some(el=>el.value===v)) $(key).value=v;
  }
  if (series.some(row=>row[0]===q.get('date'))) active=q.get('date');
  localize(langOfUrl());
  document.documentElement.classList.add('enabled');
})();
