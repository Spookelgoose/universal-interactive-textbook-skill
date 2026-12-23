"""Reader v3.4 structural gates. These cannot certify teaching quality or accuracy."""
def check(spec):
    def need(ok,why):
        if not ok: raise ValueError(why)
    def filled(obj,*keys):
        return isinstance(obj,dict) and all(isinstance(obj.get(k),str) and obj[k].strip() for k in keys)
    scope=spec.get('scope')
    need(scope in ('sample','unit','course'),'Declare scope sample, unit or course. Split units into assessable skills before building.')
    ids=set()
    if scope=='course':
        need(len(spec['lessons'])>=2,'A single lesson is a sample. Split the course into its assessed outcomes.')
        need(len(set(l.get('objective','') for l in spec['lessons']))==len(spec['lessons']),'Map each lesson to a distinct assessable subskill')
        need(len(set(l['written_transfer']['prompt'].strip() for l in spec['lessons']))==len(spec['lessons']),'Duplicate independent applications')
        need(len(set(q['prompt'].strip() for e in spec.get('exam_sets',[]) for q in e.get('items',[])))==sum(len(e.get('items',[])) for e in spec.get('exam_sets',[])),'Repeated exam questions')
    for l in spec['lessons']:
        k=l['id']
        need(k not in ids and k not in ['resume','__proto__','constructor','sec-0','toString'],k+' duplicate/reserved')
        ids.add(k)
        need(filled(l,'goal','prediction','prediction_answer','stimulus','prereq','terms'),k+' needs a concrete goal, full problem and prediction with answer')
        a=l['intuition'];t=l.get('teaching',[])
        need(2<=len(a)<=6 and len(a)==len(t),k+' split broad topics. Provide 2–6 idea pages paired with teaching entries')
        for idea,page in zip(a,t):
            need(filled(page,'title','example','question','answer') and 0<len(idea.strip())<=900,k+' each idea needs a small example and checked reasoning question')
        need(len(l['worked_steps'])>=3 and len(l.get('step_questions',[]))==len(l['worked_steps']) and all(str(v).strip() for v in l['step_questions']),k+' prompt before every worked step')
        need(len(l.get('recall',[]))==3 and all(filled(x,'question','answer') for x in l['recall']),k+' needs three spaced retrieval items')
        if l.get('svg_id'):need(filled(l,'experiment','experiment_answer') and spec.get('svg_module'),k+' missing experiment or SVG module')
        if l.get('interview_defense') is not None:
            iv=l['interview_defense']
            need(filled(iv,'code_anchor','pitch_prompt','pitch_model','followup_question','followup_answer','red_flags'),k+' interview_defense must include non-empty code_anchor, pitch_prompt, pitch_model, followup_question, followup_answer, and red_flags')
        if l.get('code_stepper') is not None:
            cs=l['code_stepper']
            need(filled(cs,'title','language') and isinstance(cs.get('code_lines'),list) and len(cs['code_lines'])>=2 and all(isinstance(ln,str) for ln in cs['code_lines']),k+' code_stepper needs title, language, and >=2 code_lines')
            steps=cs.get('steps')
            need(isinstance(steps,list) and len(steps)>=2,k+' code_stepper needs >=2 execution steps')
            for st in steps:
                need(isinstance(st,dict) and type(st.get('line'))==int and 0<=st['line']<len(cs['code_lines']) and filled(st,'note') and isinstance(st.get('state'),dict) and len(st['state'])>=1,k+' each code_stepper step needs valid 0-based int line, non-empty note, and non-empty state dict')
        prompts=set()
        for q in l['diagnostics']:
            need(filled(q,'retry','retry_answer','semantic_anchor') and type(q.get('revisit'))==int and 0<=q['revisit']<len(t),k+' link each misconception to a page and a retry')
            need(q['correct'].strip()!=q['distractor'].strip() and q['prompt'] not in prompts,k+' duplicated choices/task')
            prompts.add(q['prompt'])
        if scope=='course':
            need(len(prompts)>=3,k+' need foundation, method choice and unfamiliar cases')
            w=l['written_transfer']
            need(all(isinstance(w.get(i),int) and w[i]>0 for i in ['minutes','marks']) and filled(w,'rubric'),k+' add timing, marks and explicit partial-credit rubric')
            need(filled(l,'source','objective'),k+' missing source locator or assessed outcome')
    if scope=='course':
        need(spec.get('syllabus_crosswalk') and len(spec.get('exam_sets',[]))>=2,'Provide a source map and two cumulative exam sets')
        for exam in spec['exam_sets']:
            need(filled(exam,'title','basis') and exam.get('minutes',0)>0 and len(exam.get('items',[]))>=2,'Missing exam basis, timing or questions')
            need(all(filled(q,'prompt','model','rubric') and q.get('marks',0)>0 and q.get('lesson') in ids for q in exam['items']),'Incomplete exam question')
            need(sum(q['marks'] for q in exam['items'])==exam.get('marks'),'Exam mark total mismatch')
