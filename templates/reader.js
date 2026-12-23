  const brand=D.getElementById('courseBrand')
  brand.replaceChildren();el(brand,'span',COURSE.course_code+'  /  '+COURSE.title)
  const zh=/^zh/i.test(COURSE.lang||'')
  const tr=(en,cn)=>zh?cn:en
  const key='reader32:'+COURSE.course_code+':'+COURSE.title
  let state={}
  try{state=JSON.parse(store.get(key)||'{}')||{}}catch{}
  const drafts=new Map()
  const save=()=>store.set(key,JSON.stringify(state))
  const btn=(p,t,f,c='btn')=>{const b=el(p,'button',t,c);b.type='button';b.onclick=f;return b}
  const fold=(p,t)=>{const d=el(p,'details');el(d,'summary',t);return d}
  const panel=(t)=>{const c=el(main,'section',null,'card');el(c,'h2',t);return c}
  const info=(p,t)=>el(p,'div',t,'callout')
  const field=(p,id,label)=>{
    const a=el(p,'textarea');a.setAttribute('aria-label',label);a.placeholder=tr('Write your reasoning here…','請在此寫下推理過程……')
    a.value=drafts.get(id)||'';a.oninput=()=>drafts.set(id,a.value);return a
  }
  const table=(p,rows,head)=>{
    const box=el(p,'div',null,'table-wrap'),t=el(box,'table')
    const thead=el(t,'thead'),hr=el(thead,'tr')
    for(const x of head)el(hr,'th',x)
    const tbody=el(t,'tbody')
    for(const row of rows){
      const trEl=el(tbody,'tr');for(const x of row)el(trEl,'td',x)
    }
  }
  const trim=t=>t.replace(/^\d+[.· ]+\s*/,'')
  let pos=0,pages=[],filterQ='',printMode=false
  const activeTimers=new Set()
  function stopTimer(){for(const id of activeTimers)clearInterval(id);activeTimers.clear()}

  // Add Print/Continuous toggle button to topbar controls
  const controls=D.querySelector('.controls')
  const printBtn=btn(controls,tr('All Pages / Print','全書／列印'),()=>{printMode=!printMode;printBtn.textContent=printMode?tr('Paged Reader','返回分頁閱讀'):tr('All Pages / Print','全書／列印');if(printMode)renderAll();else go(currentIdx,pos)})
  printBtn.dataset.printtoggle='1'

  // Add sidebar search input once
  const searchInput=el(null,'input',null,'nav-search')
  searchInput.type='search'
  searchInput.placeholder=tr('Filter lessons or terms…','搜尋課次或術語……')
  searchInput.setAttribute('aria-label',tr('Filter lessons','搜尋課次'))
  searchInput.oninput=()=>{filterQ=searchInput.value.trim().toLowerCase();nav()}
  sidebar.insertBefore(searchInput,navList)

  function plan(l){
    const a=[['Start',0],...l.intuition.map((_,i)=>['Learn',i]),...l.worked_steps.map((_,i)=>['Work',i])]
    if(l.svg_id)a.push(['Explore',0])
    if(l.code_stepper)a.push(['Trace',0])
    const tail=[...l.diagnostics.map((_,i)=>['Practise',i]),['Apply',0]]
    if(l.interview_defense)tail.push(['Defend',0])
    tail.push(['Review',0])
    return [...a,...tail]
  }
  function closeNav(){sidebar.classList.remove('open');menuBtn.setAttribute('aria-expanded','false')}
  D.addEventListener('keydown',e=>{if(e.key==='Escape'&&sidebar.classList.contains('open')){closeNav();menuBtn.focus()}})

  function nav(){
    navList.replaceChildren()
    let count=COURSE.lessons.filter(l=>state[l.id]?.checked).length
    progressText.textContent=count+' / '+COURSE.lessons.length+' '+tr('written tasks self-reviewed','個獨立遷移任務已自評')
    const bar=el(progressText,'progress');bar.max=COURSE.lessons.length;bar.value=count;bar.setAttribute('aria-label',tr('Self-review progress','自評進度'))
    sections.forEach((s,i)=>{
      if(filterQ&&i>0){
        const hay=(s.title+' '+(s.terms||'')+' '+(s.bilingual_glossary||'')+' '+(s.objective||'')).toLowerCase()
        if(!hay.includes(filterQ))return
      }
      const li=el(navList,'li')
      let b=btn(li,(state[s.id]?.checked?'✓  ':'')+(i?s.title:tr('0. Study guide & exams','0. 學習指南與模擬卷')),()=>{printMode=false;printBtn.textContent=tr('All Pages / Print','全書／列印');go(i)},'nav-item')
      if(!printMode&&i===currentIdx)b.setAttribute('aria-current','page')
      if(!printMode&&i&&i===currentIdx)el(li,'small',tr('Page ','第 ')+(pos+1)+tr(' of ',' / ')+pages.length+'  ·  '+pages[pos][0],'muted')
    })
  }

  function renderExamPaper(parent,n,exam){
    const d=fold(parent,exam.title+' · '+exam.minutes+' min · '+exam.marks+' '+tr('marks','分'))
    d.dataset.exampaper=String(n)
    el(d,'p',exam.basis)
    // Live countdown timer bar (isolated per paper so Paper B's Pause never stops Paper A)
    const tBar=el(d,'div',null,'exam-timer')
    let rem=exam.minutes*60,paperTimer=null
    const stopPaper=()=>{if(paperTimer){clearInterval(paperTimer);activeTimers.delete(paperTimer);paperTimer=null}}
    const fmt=s=>`${String(Math.floor(s/60)).padStart(2,'0')}:${String(s%60).padStart(2,'0')}`
    const tDisp=el(tBar,'strong',tr('Timer: ','計時：')+fmt(rem))
    const startBtn=btn(tBar,tr('Start timer','開始計時'),()=>{
      stopPaper()
      if(rem<=0){rem=exam.minutes*60;tDisp.textContent=tr('Timer: ','計時：')+fmt(rem)}
      paperTimer=setInterval(()=>{if(rem>0){rem--;tDisp.textContent=tr('Timer: ','計時：')+fmt(rem)}else{stopPaper();tDisp.textContent=tr('Time up!','時間到！')}},1000)
      activeTimers.add(paperTimer)
    })
    startBtn.dataset.timer='start'
    const pauseBtn=btn(tBar,tr('Pause','暫停'),()=>stopPaper())
    pauseBtn.dataset.timer='pause'
    const resetBtn=btn(tBar,tr('Reset','重設'),()=>{stopPaper();rem=exam.minutes*60;tDisp.textContent=tr('Timer: ','計時：')+fmt(rem)})
    resetBtn.dataset.timer='reset'

    for(const [m,item] of exam.items.entries()){
      el(d,'h3',tr('Question ','第 ')+(m+1)+(zh?' 題':'')+' · '+item.marks+' '+tr('marks','分'))
      el(d,'p',item.prompt);field(d,'exam-'+n+'-'+m,item.prompt)
    }

    const r=fold(d,tr('Review after completing the paper','交卷後核對評分準則與自評'))
    const scoreKey='examScore_'+n
    const savedScores=state[scoreKey]??={}
    const summary=el(r,'div',null,'callout')
    summary.dataset.scorecard='1'
    const reworkBox=el(r,'div',null,'rework-list')

    function updateScorecard(){
      let earned=0,marked=0
      reworkBox.replaceChildren()
      exam.items.forEach((item,m)=>{
        const v=savedScores[m]
        if(v!=null){earned+=v;marked++}
        if(v!=null&&v<item.marks){
          const targetIdx=sections.findIndex(x=>x.id===item.lesson)
          if(targetIdx>0)btn(reworkBox,tr(`Rework Q${m+1} (${v}/${item.marks}) → Revisit lesson`,`重溫第 ${m+1} 題（${v}/${item.marks}）→ 返回課次`),()=>go(targetIdx))
        }
      })
      const pct=exam.marks?Math.round((earned/exam.marks)*100):0
      summary.textContent=tr(`Self-awarded score: ${earned} / ${exam.marks} (${pct}%) · ${marked}/${exam.items.length} questions marked. Rework lost-mark topics first.`,`自評總分：${earned} / ${exam.marks}（${pct}%）· 已評 ${marked}/${exam.items.length} 題。先重溫失分課次。`)
      state[scoreKey]=savedScores;save()
    }

    for(const [m,item] of exam.items.entries()){
      el(r,'h3',tr('Question ','第 ')+(m+1)+(zh?' 題':'')+' · '+item.marks+' '+tr('marks','分'))
      el(r,'p',item.model);info(r,item.rubric)
      const row=el(r,'div',null,'score-row')
      const lbl=el(row,'label',tr('Self-award marks: ','自評分數：'))
      const sel=el(lbl,'select')
      sel.setAttribute('aria-label',tr(`Marks for question ${m+1}`,`第${m+1}題分數`))
      const opt0=el(sel,'option','—')
      opt0.value=''
      for(let sc=0;sc<=item.marks;sc++){
        const o=el(sel,'option',`${sc} / ${item.marks}`)
        o.value=String(sc)
        if(savedScores[m]===sc)o.selected=true
      }
      sel.onchange=()=>{savedScores[m]=sel.value===''?null:Number(sel.value);updateScorecard()}
      const targetIdx=sections.findIndex(x=>x.id===item.lesson)
      if(targetIdx>0)btn(row,tr('Revisit lesson','重溫相關課次'),()=>go(targetIdx))
    }
    updateScorecard()
  }

  function intro(){
    stopTimer()
    el(main,'div',COURSE.discipline,'eyebrow');el(main,'h1',COURSE.title)
    const c=panel(tr('How to use this book','學習指南'))
    el(c,'p',COURSE.overview)
    el(c,'p',tr('Start with a prediction. Work through one idea at a time, then try the written problem without help. Use Apply to skip ahead if you already know the foundations. Your drafts stay local to this tab.','先作預測，再逐步理解概念與示範，最後不看答案獨立完成遷移練習。若已掌握基礎，可直接點選「Apply」直達高階遷移題。'))
    btn(c,tr('Start learning →','開始學習 →'),()=>go(1),'btn btn-primary')
    if(state.resume&&sections[state.resume[0]])btn(c,tr('Resume','繼續上次進度'),()=>go(...state.resume))
    if(COURSE.syllabus_crosswalk?.length)table(fold(c,tr('Course map','課程與評核對照表')),COURSE.syllabus_crosswalk,[tr('Lesson','課次'),tr('Source or topic','課程／來源'),tr('Goal','學習目標')])
    if(COURSE.exam_sets?.length)el(main,'h2',tr('Timed exam practice','限時模擬練習與自評'))
    for(const [n,exam] of (COURSE.exam_sets||[]).entries())renderExamPaper(main,n,exam)
    const due=COURSE.lessons.filter(l=>state[l.id]?.due<=Date.now())
    if(due.length){const box=panel(tr('Due for review','待間隔重溫'));for(const l of due)btn(box,l.title,()=>go(sections.indexOf(l),-1))}
  }

  function renderAll(){
    stopTimer()
    main.replaceChildren()
    el(main,'div',COURSE.discipline+' · '+tr('Continuous / Print View','全書連續閱讀／列印版'),'eyebrow')
    el(main,'h1',COURSE.title)
    el(main,'p',COURSE.overview)
    btn(main,tr('Print / Save as PDF','列印／另存 PDF'),()=>window.print(),'btn btn-primary')
    for(const [idx,l] of COURSE.lessons.entries()){
      const c=panel((idx+1)+'. '+trim(l.title))
      el(c,'p',l.goal||l.level||'')
      if(l.prereq)el(c,'p',tr('Prerequisites: ','先備知識：')+l.prereq)
      if(l.terms)el(c,'p',tr('Key terms: ','核心術語：')+l.terms)
      if(l.bilingual_glossary)info(c,tr('Bilingual Glossary: ','雙語詞彙：')+l.bilingual_glossary)
      if(l.stimulus)info(c,l.stimulus)
      l.intuition.forEach((txt,k)=>{
        const t=l.teaching?.[k]
        if(t?.title)el(c,'h3',t.title)
        el(c,'p',txt)
        if(t?.example)info(c,t.example)
      })
      if(l.comparison_table?.rows&&l.comparison_table?.headers)table(c,l.comparison_table.rows,l.comparison_table.headers)
      if(l.code_or_formula)el(c,'pre',l.code_or_formula)
      if(l.code_stepper){
        const cs=l.code_stepper
        el(c,'h3',tr('Code Execution Trace: ','程式逐行追蹤：')+cs.title)
        el(c,'pre',cs.code_lines.map((ln,k)=>String(k+1).padStart(2,' ')+' | '+ln).join('\n'))
        const sol=el(c,'ol',null,'walk')
        cs.steps.forEach(st=>{
          const entries=Object.entries(st.state||{})
          const stateTxt=entries.length?' ['+entries.map(([k,v])=>`${k}=${v}`).join(', ')+']':''
          el(sol,'li',`L${st.line+1}: ${st.note}${stateTxt}`)
        })
      }
      const ol=el(c,'ol',null,'walk')
      l.worked_steps.forEach(s=>el(ol,'li',s))
      const w=l.written_transfer
      el(c,'h3',tr('Independent Transfer','獨立遷移任務'))
      el(c,'p',w.prompt)
      const rev=fold(c,tr('Model answer & rubric','參考示例與評分準則'))
      el(rev,'p',w.model)
      if(w.rubric)el(rev,'p',w.rubric)
      if(l.interview_defense){
        const iv=l.interview_defense
        el(c,'h3',tr('Interview Defense (30-Second Spoken Pitch & Follow-Up)','面試口頭答辯（30秒講解與深挖追問）'))
        if(iv.code_anchor)info(c,tr('Code / Repo Anchor: ','程式碼位置：')+iv.code_anchor)
        el(c,'p',iv.pitch_prompt)
        const ivf=fold(c,tr('Strong Spoken Answer & Tough Follow-Up','高分口頭示例與追問應對'))
        el(ivf,'p',iv.pitch_model)
        if(iv.followup_question){el(ivf,'strong',tr('Interviewer Follow-Up: ','面試官追問：')+iv.followup_question);el(ivf,'p',iv.followup_answer||'')}
        if(iv.red_flags)info(ivf,tr('Red Flags to Avoid: ','面試避雷：')+iv.red_flags)
      }
    }
    nav();main.focus({preventScroll:true});window.scrollTo(0,0)
  }

  function lesson(l){
    stopTimer()
    const [part,i]=pages[pos],s=state[l.id]??={}
    const jump=name=>go(currentIdx,pages.findIndex(x=>x[0]===name))
    el(main,'div',tr('Lesson ','第 ')+currentIdx+' / '+COURSE.lessons.length+'  ·  '+tr('Page ','第 ')+(pos+1)+' / '+pages.length,'eyebrow')
    el(main,'h1',trim(l.title))
    const route=el(main,'div',null,'route')
    for(const name of new Set(pages.map(x=>x[0]))){
      const b=btn(route,name,()=>jump(name),'')
      b.dataset.step=name
      if(name===part)b.setAttribute('aria-current','step')
      if(name==='Apply')b.dataset.fasttrack='1'
    }
    const ref=c=>{
      if(l.stimulus)el(fold(c,tr('Question and given information','題目情境與已知條件')),'p',l.stimulus)
      if(l.code_or_formula)el(fold(c,tr('Code or formula','程式碼／公式')),'pre',l.code_or_formula)
    }
    if(part==='Start'){
      const c=panel(l.goal||tr('What you will learn','學習目標'))
      el(c,'p',l.level||trim(l.title))
      if(l.stimulus)info(c,l.stimulus)
      if(l.source)el(c,'small',l.source,'muted')
      el(c,'h3',tr('Before you begin','先備知識與術語'));el(c,'p',l.prereq);el(c,'p',l.terms)
      if(l.bilingual_glossary)info(c,tr('Bilingual Glossary: ','雙語核心詞彙：')+l.bilingual_glossary)
      if(l.prediction){el(c,'h3',tr('Make a prediction','先作預測'));el(c,'p',l.prediction);field(c,l.id+'-predict',l.prediction)}
    }else if(part==='Learn'){
      const t=l.teaching?.[i],c=panel(t?.title||tr('Idea ','概念 ')+(i+1)+' / '+l.intuition.length)
      el(c,'p',l.intuition[i])
      if(t?.example)info(c,t.example)
      if(t?.question){el(c,'h3',tr('Check your reasoning','核對推理'));el(c,'p',t.question);el(fold(c,tr('Compare your reasoning','對照思路')),'p',t.answer)}
      if(!i&&l.prediction_answer)el(fold(c,tr('Check your prediction','核對你的預測')),'p',l.prediction_answer)
      if(i===l.intuition.length-1&&l.code_or_formula)el(c,'pre',l.code_or_formula)
      el(fold(c,tr('Key terms','核心術語')),'p',l.terms)
      const m=l.comparison_table
      if(m?.rows&&m?.headers){
        const tDet=fold(c,m.caption||tr('Key Comparison Matrix','核心對照表'))
        if(i===l.intuition.length-1)tDet.open=true
        table(tDet,m.rows,m.headers)
      }
    }else if(part==='Work'){
      const c=panel(tr('Worked example','逐步示範')+'  ·  '+(i+1)+' / '+l.worked_steps.length)
      if(l.stimulus)el(c,'p',l.stimulus)
      if(i)el(c,'p',tr('Previous step — ','上一步 — ')+l.worked_steps[i-1],'muted')
      const q=l.step_questions?.[i]
      if(q){el(c,'h3',tr('Your turn','先試一步'));el(c,'p',q);field(c,l.id+'-step'+i,q)}
      const block=q?fold(c,tr('Reveal this step','展開本步推導')):c
      info(block,l.worked_steps[i])
      if(l.code_or_formula)el(fold(c,tr('Code or formula','程式碼／公式')),'pre',l.code_or_formula)
    }else if(part==='Explore'){
      const c=panel(tr('Test a prediction','互動探索與驗證'))
      el(c,'p',l.experiment||tr('Predict what will change before adjusting the control. What stays the same?','調整滑桿前先預測結果，並觀察哪些量保持不變。'))
      c.dataset.visual=l.svg_id
      if(typeof window.UTB_SVGS?.[l.svg_id]==='function')window.UTB_SVGS[l.svg_id](c)
      else info(c,tr('Interactive visual unavailable ('+l.svg_id+').','互動視覺暫時無法載入（'+l.svg_id+'）。'))
      if(l.experiment_answer)el(fold(c,tr('Explain the result','原理解說')),'p',l.experiment_answer)
    }else if(part==='Trace'){
      const cs=l.code_stepper,c=panel(tr('Interactive Code Trace · ','互動程式逐行追蹤 · ')+cs.title)
      c.dataset.codestepper='1'
      el(c,'small',(cs.language||'Code')+' · '+tr('Step through each line and watch memory/variables change in real time.','逐行執行並觀察記憶體與變數狀態變化。'),'muted')
      const ctrls=el(c,'div',null,'stepper-controls')
      const codeBox=el(c,'div',null,'code-stepper')
      const stateTitle=el(c,'h3',tr('Memory & Variable State','記憶體與變數狀態'))
      const stateGrid=el(c,'div',null,'state-grid')
      const noteBox=el(c,'div',null,'callout')
      noteBox.setAttribute('role','status')
      let stepIdx=0
      const stepLbl=el(null,'strong','')
      function renderStep(){
        const st=cs.steps[stepIdx]
        stepLbl.textContent=tr('Step ','步驟 ')+(stepIdx+1)+' / '+cs.steps.length+'  (Line '+(st.line+1)+')'
        codeBox.replaceChildren()
        cs.code_lines.forEach((ln,lnIdx)=>{
          const row=el(codeBox,'div',null,'code-line'+(lnIdx===st.line?' active':''))
          el(row,'span',String(lnIdx+1).padStart(2,' '),'line-no')
          el(row,'code',ln)
        })
        stateGrid.replaceChildren()
        Object.entries(st.state||{}).forEach(([k,v])=>{
          const kv=el(stateGrid,'div',null,'state-kv')
          el(kv,'span',k,'state-k')
          el(kv,'strong',String(v),'state-v')
        })
        noteBox.textContent=st.note
        prevB.disabled=stepIdx===0
        nextB.disabled=stepIdx===cs.steps.length-1
      }
      const prevB=btn(ctrls,tr('← Prev Step','← 上一步'),()=>{if(stepIdx>0){stepIdx--;renderStep()}})
      prevB.dataset.stepper='prev'
      const nextB=btn(ctrls,tr('Next Step →','下一步 →'),()=>{if(stepIdx<cs.steps.length-1){stepIdx++;renderStep()}},'btn btn-primary')
      nextB.dataset.stepper='next'
      const resetB=btn(ctrls,tr('Reset','重設'),()=>{stepIdx=0;renderStep()})
      resetB.dataset.stepper='reset'
      ctrls.appendChild(stepLbl)
      renderStep()
    }else if(part==='Practise'){
      const q=l.diagnostics[i],c=panel(tr('Practice','診斷辨析')+'  ·  '+(i+1)+' / '+l.diagnostics.length)
      ref(c);el(c,'p',q.prompt)
      const opts=el(c,'div'),msg=el(c,'div',null,'status-msg');msg.setAttribute('role','status')
      let missed=false
      for(const ok of Math.random()<.5?[true,false]:[false,true])btn(opts,ok?q.correct:q.distractor,()=>{
        msg.replaceChildren()
        if(!ok){
          missed=true;s.needs=true;save();info(msg,q.hint)
          btn(msg,tr('Revisit the idea','重溫相關概念'),()=>go(currentIdx,pages.findIndex(x=>x[0]==='Learn'&&x[1]===(q.revisit??0))))
          return
        }
        for(const b of opts.children)b.disabled=true
        info(msg,(missed?tr('After a hint — ','經提示修正 — '):tr('Correct — ','答對了 — '))+q.explanation)
        if(missed&&q.retry){el(msg,'p',q.retry);el(fold(msg,tr('Check your retry','核對重練')),'p',q.retry_answer)}
      },'choice-btn')
    }else if(part==='Apply'){
      const w=l.written_transfer,c=panel(tr('Independent application','獨立遷移應用'))
      if(w.minutes)el(c,'div',w.minutes+' min  ·  '+w.marks+' '+tr('marks','分'),'eyebrow')
      el(c,'p',w.prompt)
      const a=field(c,l.id,w.prompt),tip=el(c,'p',w.checklist,'callout');tip.hidden=true
      const d=fold(c,tr('Compare with a worked answer','寫好後對照示例與評分'))
      el(d,'p',w.model);el(d,'p',w.checklist);if(w.rubric)el(d,'p',w.rubric)
      if(w.bands&&w.bands.length===3){
        const bBox=el(d,'div',null,'band-box')
        el(bBox,'strong',tr('Annotated Band Comparison (Why Weaker Answers Lose Marks)','分級答卷對照（為何低分答卷失分）'))
        const bLabels=zh?['下品（失分原因）','中品（可改進處）','上品（滿分要點）']:['Weak (Why it loses marks)','Average (What is missing)','Excellent (Full-mark standard)']
        w.bands.forEach((txt,idx)=>el(bBox,'p',bLabels[idx]+': '+txt))
      }
      const hideBtn=btn(d,tr('Hide the model and revise','隱藏示例並修改'),()=>{d.open=false;tip.hidden=false;a.focus()})
      hideBtn.dataset.action='hide-revise'
      const mark=btn(d,tr('Record self-review','記錄自評'),()=>{
        if(!a.value.trim()){a.focus();return}
        s.checked=true;s.next=0;s.due=Date.now()+86400000;save();nav();jump('Review')
      },'btn btn-primary')
      mark.dataset.action='record-review'
      mark.disabled=!a.value.trim()
      a.addEventListener('input',()=>{mark.disabled=!a.value.trim()})
      el(d,'small',tr('Self-review records an attempt, not an exam grade.','自評僅供學習記錄，並非正式評分。'),'muted')
    }else if(part==='Defend'){
      const iv=l.interview_defense,c=panel(tr('Interview Defense · 30-Second Verbal Walkthrough','面試答辯 · 30秒口頭拆解'))
      c.dataset.defend='1'
      if(iv.code_anchor)info(c,tr('Exact Code / Repo Anchor: ','對應專案檔案：')+iv.code_anchor)
      const tBar=el(c,'div',null,'exam-timer')
      let rem=30,pitchTimer=null
      const stopPitch=()=>{if(pitchTimer){clearInterval(pitchTimer);activeTimers.delete(pitchTimer);pitchTimer=null}}
      const tDisp=el(tBar,'strong',tr('30s Pitch Timer: 00:30','30秒講解計時：00:30'))
      const pStart=btn(tBar,tr('Start 30s Pitch','開始30秒計時'),()=>{
        stopPitch();rem=30;tDisp.textContent=tr('30s Pitch Timer: 00:30','30秒講解計時：00:30')
        pitchTimer=setInterval(()=>{if(rem>0){rem--;tDisp.textContent=tr('30s Pitch Timer: 00:','30秒講解計時：00:')+String(rem).padStart(2,'0')}else{stopPitch();tDisp.textContent=tr('Time up! Wrap up in 1 sentence.','時間到！用一句話收尾。')}},1000)
        activeTimers.add(pitchTimer)
      },'btn btn-primary')
      pStart.dataset.pitchStart='1'
      const pReset=btn(tBar,tr('Reset','重設'),()=>{stopPitch();rem=30;tDisp.textContent=tr('30s Pitch Timer: 00:30','30秒講解計時：00:30')})
      pReset.dataset.pitchReset='1'
      el(c,'h3',tr('Interviewer Prompt (Speak Out Loud First)','面試官提問（先開口講一遍）'))
      el(c,'p',iv.pitch_prompt)
      field(c,l.id+'-pitch',iv.pitch_prompt)
      const pFold=fold(c,tr('Compare with Strong ("Hire") Spoken Answer','對照高分口頭回答'))
      pFold.dataset.pitchFold='1'
      el(pFold,'p',iv.pitch_model)
      if(iv.red_flags)info(pFold,tr('Red Flags to Avoid: ','常見失分雷區：')+iv.red_flags)
      if(iv.followup_question){
        el(c,'h3',tr('Tough Follow-Up Trap','高難度追問陷阱'))
        el(c,'p',iv.followup_question)
        field(c,l.id+'-followup',iv.followup_question)
        el(fold(c,tr('Reveal Model Rebuttal','展開高分反擊思路')),'p',iv.followup_answer||'')
      }
    }else{
      const c=panel(tr('Recall without notes','無筆記間隔提取'))
      el(c,'p',s.needs?tr('A practice answer needed help. Explain your first mistake before you try again.','早前練習曾需提示。先說明首個失誤，再重新推演。'):tr('Explain the method and when it fails.','請說明解題方法及其失效邊界條件。'))
      const j=Math.min(s.next||0,2),r=l.recall?.[j]
      el(c,'p',r?.question||tr('Construct a new example. Solve it and justify each step.','自擬一道變式題，完整求解並說明每步理據。'))
      const a=field(c,l.id+'-r'+j,'Recall attempt')
      if(r)el(fold(c,tr('Check your explanation','核對解說')),'p',r.answer)
      if(s.checked){
        info(c,s.next===3?tr('Three reviews recorded.','已完成三次間隔重溫。'):s.due>Date.now()?tr('Review on ','下次重溫：')+new Date(s.due).toLocaleDateString():tr('Review due','已到重溫時間'))
        if(s.due<=Date.now()&&s.next<3)btn(c,tr('I solved it unaided','已獨立完成'),()=>{
          if(!a.value.trim()){a.focus();return}
          s.next++;s.needs=false;s.due=s.next===3?Number.MAX_SAFE_INTEGER:Date.now()+[0,2,4][s.next]*86400000;save();go(currentIdx,-1)
        })
      }else btn(c,tr('Attempt the written task','先完成獨立遷移題'),()=>jump('Apply'))
      btn(c,tr('Review the explanation','重溫概念頁'),()=>jump('Learn'))
    }
  }
  function go(idx,page=0){
    closeNav();printMode=false;currentIdx=idx;pages=idx?plan(sections[idx]):[]
    pos=page<0?Math.max(0,pages.length-1):Math.min(page,Math.max(0,pages.length-1))
    main.replaceChildren()
    if(idx){
      state.resume=[idx,pos];lesson(sections[idx]);save()
      const footer=el(main,'div',null,'pager')
      const prevBtn=btn(footer,tr('← Previous','← 上一頁'),()=>pos?go(idx,pos-1):go(idx-1,-1))
      prevBtn.dataset.nav='prev'
      const more=pos+1<pages.length
      const nextBtn=btn(footer,more?tr('Next →','下一頁 →'):idx+1<sections.length?tr('Next lesson →','下一課 →'):tr('Study guide','學習指南'),()=>more?go(idx,pos+1):go((idx+1)%sections.length),'btn btn-primary')
      nextBtn.dataset.nav=more?'next':idx+1<sections.length?'next-lesson':'guide'
    }else intro()
    nav();main.focus({preventScroll:true});window.scrollTo(0,0)
  }
  window.UTB_INSPECT={go,setTheme,renderAll,sectionCount:()=>sections.length,currentId:()=>sections[currentIdx].id,pageCount:()=>pages.length,page:()=>pos}
  go(0)
