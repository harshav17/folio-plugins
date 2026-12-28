"""Optional portable reference implementation. No service, IO or model calls."""
from datetime import date
from uuid import UUID

STATES={'unread','read','revisit','archived','kept'}

def validate(state):
    if not isinstance(state,dict) or not state.keys() <= {
        'status','priority','minutes','read_on','revisit_on','prompted_on','kept_id','note','pending_keep'
    }:
        raise ValueError('Unknown reading.v1 field')
    if state.get('status') not in STATES:
        raise ValueError('Invalid status')
    priority=state.get('priority',0)
    if type(priority) is not int or not 0<=priority<=3:
        raise ValueError('Priority must be 0–3')
    if 'minutes' in state and (type(state['minutes']) is not int or not 1<=state['minutes']<=1440):
        raise ValueError('Invalid estimated minutes')
    for field in ('read_on','revisit_on','prompted_on'):
        if field in state and date.fromisoformat(state[field]).isoformat()!=state[field]:
            raise ValueError('Use YYYY-MM-DD')
    if state['status']=='revisit' and 'revisit_on' not in state:
        raise ValueError('Specify a revisit date')
    if state['status']=='kept' and not state.get('kept_id'):
        raise ValueError('Keep requires the ordinary note ID')
    if 'pending_keep' in state:
        intent=state['pending_keep']
        if state['status']!='read' or not isinstance(intent,dict) or set(intent)!={'request_id','title'}:
            raise ValueError('A pending keep requires a read item, request UUID and approved title')
        if not isinstance(intent['title'],str) or not 1<=len(intent['title'].strip())<=160:
            raise ValueError('Invalid pending note title')
        if not isinstance(intent['request_id'],str) or str(UUID(intent['request_id']))!=intent['request_id']:
            raise ValueError('Invalid capture UUID')
    if 'kept_id' in state:
        if not isinstance(state['kept_id'],str) or str(UUID(state['kept_id']))!=state['kept_id']:
            raise ValueError('Invalid kept note ID')
    if 'note' in state and (not isinstance(state['note'],str) or len(state['note'])>2000):
        raise ValueError('Invalid personal note')
    return state

def recommend(items,today,minutes=None,interests=()):
    out=[]
    for item in items:
        entry=item.get('states',{}).get('reading.v1')
        if not entry:continue
        try:s=validate(entry['data'])
        except (ValueError,TypeError,KeyError):continue
        if s['status']!='unread' and not (s['status']=='revisit' and s['revisit_on']<=today.isoformat()):continue
        # An unknown estimate is neutral, not a guarantee it fits.
        fit=0 if minutes is None else (1 if 'minutes' not in s else (0 if s['minutes']<=minutes else 2))
        matches=len(set(item['categories']) & set(interests))
        out.append(((fit,-matches,-s.get('priority',0),item['created_at'],item['id']),item))
    return [item for _,item in sorted(out,key=lambda pair:pair[0])[:3]]
