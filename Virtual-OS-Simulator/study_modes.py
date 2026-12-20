from study.mode import Mode, factor, target, extract
from engine import schedule,paging,banker,deadlock

def cpu_metrics(result):
    rows=result['processes']
    return {'waiting':result['waiting'],'turnaround':result['turnaround'],
            'utilization':result['utilization'],'max_wait':max(p['waiting'] for p in rows),
            'context_switches':sum(a['id']!=b['id'] for a,b in zip(result['timeline'],result['timeline'][1:]))}

def page_metrics(result):
    return {**result,'hit_rate':100*result['hits']/(result['hits']+result['faults'])}

def banker_metrics(result):
    return {'safe':int(result['safe']),'finished':len(result['sequence']),'unfinished':len(result['unfinished'])}

def deadlock_metrics(result):
    return {'detected':int(result['detected']),'deadlocked':len(result['deadlocked'])}

MODES={
 'cpu':Mode('CPU scheduling',lambda d:schedule(**d),cpu_metrics,
            ('waiting','turnaround','utilization','max_wait','context_switches'),
            {'processes':[{'arrival':0,'burst':8,'priority':2},{'arrival':1,'burst':3,'priority':1},
                          {'arrival':2,'burst':5,'priority':0}],'algorithm':'fcfs','quantum':2},
            (factor('/algorithm','fcfs','sjf','rr','srtf'),factor('/quantum',2,4)),
            (target('waiting','max',7),),None),
 'paging':Mode('Page replacement',lambda d:paging(**d),page_metrics,('faults','hits','hit_rate'),
               {'refs':[1,2,3,2,4,1,2,5,3,2,4,1,5,2],'capacity':3,'algorithm':'lru'},
               (factor('/algorithm','fifo','lru','optimal'),factor('/capacity',2,3,4)),
               (target('hit_rate','min',30),),None),
 'banker':Mode('Banker safety',lambda d:banker(**d),banker_metrics,('safe','finished','unfinished'),
               {'available':[2,1],'allocation':[[1,0],[1,1]],'maximum':[[3,1],[2,2]]},
               (factor('/available/0',0,1,2,3),),(target('safe','min',1),),None),
 'deadlock':Mode('Wait-for graph',lambda d:deadlock(**d),deadlock_metrics,('detected','deadlocked'),
                 {'edges':[['A','B'],['B','C'],['C','A']]},
                 (factor('/edges/2/1','A','D'),),(target('detected','max',0),),None),
}
