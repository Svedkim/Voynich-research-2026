(function() {
 const test=(pass,name)=>{if(!pass)throw new Error(name)};
 try {
  let calls=0;
  for (let k in S){openStudy(k);test(main.innerText.includes(S[k].title),k);calls++}
  for (let k of [0,1,2,3,4,5]){readDoc(k);test(document.querySelector('article').textContent.length>2400,'doc '+k);calls++}
  for (let k of ['r1','r365','r398','H01','Z15']){jumpId(k);test(results.length===1,k);calls++}
  go(3);test(results.length===398,'questions');
  go(4);test(results.length===56,'claims');
  jumpLine('IPR-901');test(results.length===1&&same[results[0][5]].length===6,'M1');
  jumpLine('f108v.52');test(results.length===483,'f108v.52');
  jumpLine('f108v.52:3');test(results.length>5&&results.length<483,'g3');
  jumpLine('f84r.22');test(results.length===L['f84r.22'].records,'f84r.22');
  jumpPhoto('f75v.44');test(results.length===30,'photo count');
  go(6);test(results.length===P.length,'photo total');
  go(7);test(results.length===N.length,'negative total');
  for(let k in S){jumpNeg(k);test(results.length===N.filter(x=>x.study_id===k).length,'negatives for '+k)}
  test(!main.innerHTML.includes('undefined'),'all fields populated');
  test(N.length>0,'negative register absent');
  go(7);document.querySelector('details').open=true;document.querySelector('#output').scrollIntoView();document.title='PASS '+calls+' checks, all targets. N='+N.length;
 } catch(e) {document.title='FAIL '+e.message}
})();
