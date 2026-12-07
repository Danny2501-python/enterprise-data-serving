import csv, random
from datetime import date, timedelta
from pathlib import Path

def generate(path, n=5000):
    rng = random.Random(42)
    with open(path, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['loan_id','customer_id','segment','origination_date','outstanding_vnd','dpd'])
        for i in range(1,n+1):
            w.writerow([i,rng.randint(1,3500),rng.choice(['Retail','SME','Corporate']),date(2025,1,1)+timedelta(days=rng.randrange(365)),rng.randrange(1,1000)*1000000,rng.choices([0,15,45,75,100],[85,7,4,2,2])[0]])
if __name__ == '__main__':
    Path('seeds').mkdir(exist_ok=True)
    generate('seeds/loans.csv')
