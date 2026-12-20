"""Deterministic, bounded operating system simulations."""
def schedule(processes, algorithm='fcfs', quantum=2):
    if algorithm not in ('fcfs','sjf','priority','rr','srtf'): raise ValueError('Unknown algorithm')
    if type(quantum) is not int or not 1 <= quantum <= 100: raise ValueError('Invalid quantum')
    if not isinstance(processes,list) or not 1 <= len(processes) <= 40: raise ValueError('Use 1–40 processes')
    jobs=[]
    for i,p in enumerate(processes):
        a,b,r=p.get('arrival',0),p.get('burst'),p.get('priority',0)
        if any(type(x) is not int for x in (a,b,r)) or not 0<=a<=200 or not 1<=b<=100 or not 0<=r<=100: raise ValueError('Invalid process parameters')
        jobs.append(dict(id=f'P{i+1}',arrival=a,burst=b,priority=r,left=b))
    pending=sorted(jobs,key=lambda p:p['arrival']); ready=[]; timeline=[]; t=0; current=None; slice_left=0
    while pending or ready or current:
        while pending and pending[0]['arrival']<=t: ready.append(pending.pop(0))
        if current and (algorithm=='srtf' or (algorithm=='rr' and slice_left==0)):
            ready.append(current); current=None
        if not current and ready:
            if algorithm in ('sjf','srtf','priority'):
                key={'sjf':'burst','srtf':'left','priority':'priority'}[algorithm]; ready.sort(key=lambda p:(p[key],p['arrival'],p['id']))
            current=ready.pop(0); slice_left=quantum
        label=current['id'] if current else 'Idle'
        if timeline and timeline[-1]['id']==label: timeline[-1]['end']=t+1
        else: timeline.append(dict(id=label,start=t,end=t+1))
        t+=1
        if current:
            current['left']-=1; slice_left-=1
            if current['left']==0: current['finish']=t; current=None
    for p in jobs:
        p['turnaround']=p['finish']-p['arrival']; p['waiting']=p['turnaround']-p['burst']
    return dict(processes=jobs,timeline=timeline,waiting=sum(p['waiting'] for p in jobs)/len(jobs),turnaround=sum(p['turnaround'] for p in jobs)/len(jobs),utilization=100*sum(p['burst'] for p in jobs)/t)

def paging(refs, capacity, algorithm):
    if type(capacity) is not int or not 1<=capacity<=30 or not isinstance(refs,list) or not 1<=len(refs)<=500 or any(type(x) is not int or not 0<=x<=10000 for x in refs): raise ValueError('Invalid page input')
    if algorithm not in ('fifo','lru','optimal'): raise ValueError('Unknown replacement policy')
    frames=[]; steps=[]; faults=0
    for i,p in enumerate(refs):
        hit=p in frames
        if hit and algorithm=='lru': frames.remove(p); frames.append(p)
        if not hit:
            faults+=1
            if len(frames)==capacity:
                if algorithm=='optimal':
                    future=refs[i+1:]; victim=max(frames,key=lambda x:future.index(x) if x in future else float('inf')); frames.remove(victim)
                else: frames.pop(0)
            frames.append(p)
        steps.append(dict(page=p,hit=hit,frames=frames.copy()))
    return dict(faults=faults,hits=len(refs)-faults,steps=steps)

def banker(available, allocation, maximum):
    if not isinstance(available,list) or not 1<=len(available)<=10 or not isinstance(allocation,list) or not 1<=len(allocation)<=40 or len(allocation)!=len(maximum): raise ValueError('Invalid dimensions')
    rows=[available]+allocation+maximum
    if any(not isinstance(row,list) or len(row)!=len(available) or any(type(x) is not int or not 0<=x<=10000 for x in row) for row in rows): raise ValueError('Invalid resource values')
    if any(a>m for ar,mr in zip(allocation,maximum) for a,m in zip(ar,mr)): raise ValueError('Allocation exceeds maximum')
    work=available.copy(); remaining=list(range(len(allocation))); sequence=[]
    while remaining:
        candidate=next((i for i in remaining if all(m-a<=w for m,a,w in zip(maximum[i],allocation[i],work))),None)
        if candidate is None: break
        remaining.remove(candidate); sequence.append(candidate); work=[w+a for w,a in zip(work,allocation[candidate])]
    return dict(safe=not remaining,sequence=sequence,unfinished=remaining,available_after=work)

def deadlock(edges):
    if not isinstance(edges,list) or len(edges)>200 or any(not isinstance(e,list) or len(e)!=2 or any(not isinstance(n,str) or not 1<=len(n)<=30 for n in e) for e in edges): raise ValueError('Invalid wait-for graph')
    graph={n:[] for e in edges for n in e}
    for a,b in edges: graph[a].append(b)
    cycles=set()
    for root in graph:
        seen=set(); stack=list(graph[root])
        while stack:
            n=stack.pop()
            if n==root: cycles.add(root); break
            if n not in seen: seen.add(n); stack.extend(graph[n])
    return dict(deadlocked=sorted(cycles),detected=bool(cycles))
