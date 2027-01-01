import pytest
from app.slots import map_codes,template_rows
from app.models import SlotTemplate

def test_grid_transcription(db):
    rows=template_rows()
    assert len(rows)==115
    assert len([s for s in rows if s['system']=='LAB'])==60
    assert {s['code'] for s in rows if s['system']=='LAB'}=={f'L{i}' for i in range(1,61)}
    assert [(s.day,s.start,s.end) for s in map_codes(db,'THEORY',['A1'])]==[(0,480,530),(2,540,590)]
    assert [(s.day,s.start,s.end) for s in map_codes(db,'THEORY',['A2'])]==[(0,840,890),(2,900,950)]
    assert [(s.day,s.start,s.end) for s in map_codes(db,'THEORY',['V7'])]==[(4,1141,1190)]
    assert map_codes(db,'LAB',['L6'])[0].end==800
    assert map_codes(db,'LAB',['L36'])[0].start==1111
    assert map_codes(db,'LAB',['L60'])[0].end==1160
    assert map_codes(db,'THEORY',['TDD2'])[0].day==4
    assert db.query(SlotTemplate).filter_by(system='THEORY',period=6).count()==0
    assert db.query(SlotTemplate).filter_by(system='THEORY',period=12).count()==0
    assert db.query(SlotTemplate).filter_by(system='LAB',period=13).count()==0

def test_distinct_systems(db):
    theory=map_codes(db,'THEORY',['F1'])[0]
    lab=map_codes(db,'LAB',['L2'])[0]
    assert theory.label==lab.label=='F1/L2'
    assert (theory.start,theory.end)==(540,590)
    assert (lab.start,lab.end)==(531,580)
    with pytest.raises(ValueError): map_codes(db,'LAB',['A1'])
    with pytest.raises(ValueError): map_codes(db,'THEORY',['A1/L1'])

def test_every_lab_clock_boundary():
    from app.slots import LAB_TIMES, THEORY_TIMES
    rows=template_rows()
    assert sum(r['system']=='THEORY' for r in rows)==55
    for day in range(5):
        labs=[r for r in rows if r['day']==day and r['system']=='LAB']
        assert [(r['start'],r['end']) for r in labs]==LAB_TIMES
        assert all(not (r['start']<840 and r['end']>800) for r in labs)
    for r in rows:
        if r['system']=='THEORY':
            assert (r['start'],r['end'])==THEORY_TIMES[r['period']-1]

def test_overlap_import_preserves_previous_schedule(client):
    from conftest import headers
    h=headers(client,'krishna@unisync.local')
    old=client.get('/schedule',headers=h).json()['slots']
    r=client.put('/schedule',headers=h,json={'selections':[{'system':'THEORY','codes':['F1']},{'system':'LAB','codes':['L2']}]})
    assert r.status_code==409
    assert client.get('/schedule',headers=h).json()['slots']==old
