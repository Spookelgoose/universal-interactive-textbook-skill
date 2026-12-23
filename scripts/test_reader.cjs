const {chromium}=require(process.env.PW_MODULE||'playwright'),fs=require('fs'),path=require('path'),url=require('url'),os=require('os'),cp=require('child_process')
;(async()=>{
 const b=await chromium.launch({executablePath:process.env.CHROME_BIN})
 let count=0,errors=[],tmpFiles=[]
 try{
  let targets=process.argv.slice(2)
  if(!targets.length){
   const tmpHtml=path.join(os.tmpdir(),'utb_template_test_'+Date.now()+'.html')
   cp.execFileSync(process.env.PYTHON||'python',['-X','utf8','scripts/build_textbook.py','templates/course-spec.template.json','--out',tmpHtml],{stdio:'inherit'})
   targets=[tmpHtml];tmpFiles.push(tmpHtml)
  }
  for(const file of targets){
   const p=await b.newPage({offline:true})
   p.on('pageerror',e=>errors.push(e.message))
   await p.addInitScript(()=>Object.defineProperty(window,'localStorage',{get(){throw new Error('denied')}}))
   await p.goto(url.pathToFileURL(path.resolve(file)).href)
   for(const width of [320,820,1360]){
    await p.setViewportSize({width,height:850})
    for(const mode of ['light','dark']){
     await p.reload();count+=await p.evaluate(mode=>{
      const api=window.UTB_INSPECT,D=document,q=s=>D.querySelector(s),main=q('main'),data=JSON.parse(q('#courseData').textContent)
      const check=(v,t)=>{if(!v)throw Error(t+' '+api.currentId()+' page '+api.page())}
      const click=t=>{const x=[...main.querySelectorAll('button')].find(x=>x.textContent===t);check(x,'button '+t);x.click()}
      const clickSel=(sel,fallbackText)=>{const x=main.querySelector(sel)||[...main.querySelectorAll('button')].find(b=>b.textContent===fallbackText);check(x,'button '+(fallbackText||sel));x.click()}
      api.setTheme(mode);api.go(0)
      // Verify sidebar search filter works without error
      const search=q('.nav-search');check(search,'missing search');search.value=data.lessons[0].title.slice(0,5);search.dispatchEvent(new Event('input'));search.value='';search.dispatchEvent(new Event('input'))
      let total=1
      for(const paper of data.exam_sets||[]){
       const box=[...main.querySelectorAll('details')].find(x=>x.firstChild.textContent.startsWith(paper.title))
       check(box,'paper');box.open=true
       check(box.querySelector('.exam-timer'),'missing timer')
       check(box.querySelectorAll('textarea').length===paper.items.length&&!box.querySelector('details').open,'exam')
       const rev=box.querySelector('details');rev.open=true;check(box.textContent.includes(paper.items[0].rubric),'rubric')
       // Verify self-marking scorecard updates and surfaces lost-mark rework button
       const sel=rev.querySelector('select');check(sel,'missing score select')
       sel.value='0';sel.dispatchEvent(new Event('change'))
       check(rev.querySelector('[data-scorecard]').textContent.includes('0 / '+paper.marks),'scorecard update')
       check(rev.querySelector('.rework-list button'),'lost-mark rework button missing')
      }
      // Verify per-paper timers start/pause/reset cleanly without interfering
      const examTimers=[...main.querySelectorAll('[data-exampaper] .exam-timer')]
      if(examTimers.length>=2){
       examTimers[0].querySelector('[data-timer="start"]')?.click()
       examTimers[1].querySelector('[data-timer="pause"]')?.click()
       examTimers[0].querySelector('[data-timer="reset"]')?.click()
      }
      for(const [i,l] of data.lessons.entries()){
       api.go(i+1);let diag=0,sawTrace=false,sawDefend=false
       const pages=api.pageCount()
       for(let j=0;j<pages;j++){
        check(api.page()===j,'pager');check(D.documentElement.scrollWidth<=innerWidth+1&&main.scrollWidth<=main.clientWidth+2,'overflow '+innerWidth)
        const step=q('.route [aria-current]').textContent
        if(step==='Explore'){check(q('main svg'),'missing SVG');api.setTheme(mode==='light'?'dark':'light');api.setTheme(mode)}
        if(step==='Trace'){
         sawTrace=true
         check(q('[data-codestepper]'),'missing code_stepper panel')
         const prevB=q('[data-stepper="prev"]'),nextB=q('[data-stepper="next"]'),resetB=q('[data-stepper="reset"]')
         check(prevB&&nextB&&resetB,'missing stepper controls')
         check(prevB.disabled,'stepper prev should start disabled')
         check(main.querySelectorAll('.state-kv').length>=1,'missing initial .state-kv')
         check(q('.code-line.active'),'missing active code line')
         nextB.click()
         check(!prevB.disabled,'stepper prev should enable after Next Step')
         check(main.querySelectorAll('.state-kv').length>=1,'missing .state-kv after Next Step')
         prevB.click()
         check(prevB.disabled,'stepper prev should disable after returning to step 1')
         nextB.click();resetB.click()
         check(prevB.disabled,'stepper reset did not return to step 1')
        }
        if(step==='Practise'){
         const x=l.diagnostics[diag++];click(x.distractor);check(main.textContent.includes(x.hint),'hint');click(x.correct);check(main.textContent.includes(x.retry),'retry')
        }
        if(step==='Apply'){
         const a=q('main textarea');const r=q('main details');check(!r.open,'spoiler')
         r.open=true;check(r.querySelector('[data-action="record-review"], button:last-of-type').disabled,'false completion')
         a.value='attempt';a.dispatchEvent(new Event('input'));clickSel('[data-action="hide-revise"]','Hide the model and revise')
         check(!r.open&&a.value==='attempt','draft lost')
         r.open=true;clickSel('[data-action="record-review"]','Record self-review');check(api.page()===pages-1,'review')
         // Navigate back to Apply: if interview_defense exists, Review -> Previous hits Defend first, then Previous hits Apply
         clickSel('[data-nav="prev"]','← Previous')
         if(l.interview_defense){
          check(q('.route [aria-current]').textContent==='Defend','previous from review should land on Defend')
          clickSel('[data-nav="prev"]','← Previous')
         }
         check(q('.route [aria-current]').textContent==='Apply'&&api.page()===j,'failed to return to Apply')
         check(q('main textarea').value==='attempt','draft lost on previous')
        }
        if(step==='Defend'){
         sawDefend=true
         const timer=q('main .exam-timer');check(timer&&timer.textContent.includes('00:30'),'missing 30s defend timer')
         const pStart=q('[data-pitch-start]'),pReset=q('[data-pitch-reset]')
         check(pStart&&pReset,'missing defend timer controls')
         pStart.click();pReset.click()
         check(timer.textContent.includes('00:30'),'defend timer reset failed')
         const pFold=q('[data-pitch-fold]')||q('main details')
         check(pFold&&!pFold.open,'defend pitch fold spoiler')
         pFold.open=true
         check(pFold.textContent.includes(l.interview_defense.pitch_model),'missing defend pitch_model')
        }
        total++
        if(j<pages-1) clickSel('[data-nav="next"]','Next →')
       }
       check(diag===l.diagnostics.length,'diagnostics')
       if(l.code_stepper)check(sawTrace,'did not visit Trace page')
       if(l.interview_defense)check(sawDefend,'did not visit Defend page')
       if(i+1<data.lessons.length){clickSel('[data-nav="next-lesson"]','Next lesson →');clickSel('[data-nav="prev"]','← Previous');check(api.currentId()===l.id&&api.page()===pages-1,'boundary')}
      }
      // Verify Continuous / Print view renders cleanly without overflow and includes code_stepper state
      api.renderAll();check(D.documentElement.scrollWidth<=innerWidth+1,'print view overflow '+innerWidth)
      for(const l of data.lessons){
       if(l.code_stepper){
        const [k,v]=Object.entries(l.code_stepper.steps[0].state)[0]
        check(main.textContent.includes(`${k}=${v}`),'print view missing code_stepper state')
       }
      }
      return total+1
     },mode)
    }
   }
   await p.close()
  }
  if(errors.length)throw Error(errors.join(','))
  console.log('PASS',count,'views')
 }finally{
  await b.close()
  for(const f of tmpFiles){try{fs.unlinkSync(f)}catch{}}
 }
})().catch(e=>{console.error(e);process.exitCode=1})
