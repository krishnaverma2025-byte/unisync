from conftest import headers
from app.models import User, PersonalEvent
from app.social import busy_for

def test_invitation_consent_and_conflict(client,db):
    host=headers(client,'krishna@unisync.local')
    guest=headers(client,'aanya@unisync.local')
    outsider=headers(client,'rohan@unisync.local')
    aanya=db.query(User).filter_by(email='aanya@unisync.local').one()
    m=client.post('/meetups',headers=host,json=dict(title='Lunch',day=1,start=800,end=840,user_ids=[aanya.id]))
    assert m.status_code==200
    path=f"/meetups/{m.json()['id']}/rsvp"
    assert (800,840) not in busy_for(db,aanya,1)
    assert client.post(path,headers=outsider,json={'status':'accepted'}).status_code==403
    assert client.post(path,headers=guest,json={'status':'accepted'}).status_code==200
    db.expire_all()
    assert (800,840) in busy_for(db,aanya,1)
    assert client.post(path,headers=guest,json={'status':'accepted'}).status_code==200
    assert client.post(path,headers=guest,json={'status':'declined'}).status_code==200
    db.expire_all()
    assert (800,840) not in busy_for(db,aanya,1)
    db.add(PersonalEvent(user_id=aanya.id,title='Private',day=1,start=810,end=830));db.commit()
    assert client.post(path,headers=guest,json={'status':'accepted'}).status_code==409

def test_legacy_meetups_migrate_without_inventing_consent(tmp_path):
    from sqlalchemy import create_engine,text,inspect
    from app.migrations import migrate
    engine=create_engine('sqlite:///'+str(tmp_path/'legacy.db'))
    with engine.begin() as c:
        c.execute(text('CREATE TABLE meetup_members (id INTEGER PRIMARY KEY, meetup_id INTEGER, user_id INTEGER)'))
        c.execute(text('INSERT INTO meetup_members VALUES (1,1,3)'))
    migrate(engine);migrate(engine)
    with engine.connect() as c:
        assert c.execute(text('SELECT status FROM meetup_members')).scalar()=='invited'
    engine.dispose()
