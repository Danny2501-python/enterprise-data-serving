"""Independent demonstration of idempotent event ingestion and SCD Type 2."""
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS events (
 event_id TEXT PRIMARY KEY, customer_id INTEGER NOT NULL,
 effective_date TEXT NOT NULL, segment TEXT NOT NULL,
 UNIQUE(customer_id,effective_date));
CREATE TABLE IF NOT EXISTS dim_customer (
 customer_id INTEGER NOT NULL, segment TEXT NOT NULL,
 valid_from TEXT NOT NULL, valid_to TEXT,
 PRIMARY KEY(customer_id,valid_from));
CREATE UNIQUE INDEX IF NOT EXISTS one_current_customer
 ON dim_customer(customer_id) WHERE valid_to IS NULL;
"""

def apply_events(db, rows):
    db.executescript(SCHEMA)
    with db:
        affected=set()
        for row in rows:
            event_id, customer_id, effective_date, segment=row
            previous=db.execute('SELECT * FROM events WHERE event_id=?',(event_id,)).fetchone()
            if previous is not None:
                if tuple(previous)!=tuple(row):
                    raise ValueError('Conflicting event replay')
                continue
            db.execute('INSERT INTO events VALUES (?,?,?,?)',row)
            affected.add(customer_id)
        for cid in affected:
            changes=[]
            for dt,seg in db.execute('SELECT effective_date,segment FROM events WHERE customer_id=? ORDER BY effective_date',(cid,)):
                if not changes or changes[-1][1]!=seg:
                    changes.append((dt,seg))
            db.execute('DELETE FROM dim_customer WHERE customer_id=?',(cid,))
            db.executemany('INSERT INTO dim_customer VALUES(?,?,?,?)',[(cid,seg,dt,changes[i+1][0] if i+1<len(changes) else None) for i,(dt,seg) in enumerate(changes)])
    return len(affected)

if __name__=='__main__':
    db=sqlite3.connect(':memory:')
    apply_events(db,[('demo-1',1,'2026-01-01','Retail'),('demo-3',1,'2026-03-01','SME')])
    apply_events(db,[('demo-2',1,'2026-02-01','Corporate')])
    for row in db.execute('SELECT * FROM dim_customer ORDER BY valid_from'): print(row)
