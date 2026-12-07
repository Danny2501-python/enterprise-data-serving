import argparse, csv, json, sqlite3, tempfile
from pathlib import Path
from generate import generate

def build(output, n=5000):
    output=Path(output); output.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output) as temp:
        temp=Path(temp); generate(temp/'loans.csv',n)
        with sqlite3.connect(temp/'portfolio.sqlite') as db:
            db.executescript("""create table loans(loan_id integer primary key, customer_id integer not null,
                segment text not null check(segment in ('Retail','SME','Corporate')),
                origination_date text not null, outstanding_vnd integer not null check(outstanding_vnd>=0),
                dpd integer not null check(dpd>=0));""")
            with (temp/'loans.csv').open() as f:
                db.executemany('insert into loans values(?,?,?,?,?,?)',list(csv.reader(f))[1:])
            db.execute('create index idx_loans_segment on loans(segment)')
            db.executescript((Path(__file__).parent/'sql'/'marts.sql').read_text())
            count,total=db.execute('select count(*),sum(outstanding_vnd) from loans').fetchone()
            check=db.execute('select sum(loan_count),sum(outstanding_vnd) from mart_segment').fetchone()
            if count!=n or check!=(count,total): raise ValueError('Reconciliation failed')
            db.row_factory=sqlite3.Row
            report={k:[dict(r) for r in db.execute('select * from '+k)] for k in ('mart_portfolio','mart_segment','mart_dpd','mart_origination_month')}
        (temp/'metrics.json').write_text(json.dumps(report,indent=2))
        for name in ('loans.csv','portfolio.sqlite','metrics.json'): (temp/name).replace(output/name)
    return report

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--output',default='output'); p.add_argument('--rows',type=int,default=5000); a=p.parse_args()
    if a.rows<1: p.error('--rows must be positive')
    print(json.dumps(build(a.output,a.rows)['mart_portfolio'],indent=2))
