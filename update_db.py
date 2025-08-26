from pymongo import MongoClient
from datetime import datetime

client = MongoClient('mongodb://localhost:27017/')
db = client['employee_leave_management_system']

print('Updating employees collection...')
result1 = db.employees.update_many(
    {},
    {
        '$set': {
            'leave_balance': {'annual': 12, 'sick': 10, 'casual': 8},
            'join_date': datetime.now()
        }
    }
)
print(f'Updated {result1.modified_count} employees')

print('Updating leaves collection...')
result2 = db.leaves.update_many({'status': None}, {'$set': {'status': 'Pending'}})
print(f'Updated {result2.modified_count} leaves')

print('Calculating duration days for existing leaves...')
leaves = list(db.leaves.find())
updated_count = 0

for leave in leaves:
    if 'start_date' in leave and 'end_date' in leave:
        duration_days = (leave['end_date'] - leave['start_date']).days + 1
        db.leaves.update_one({'_id': leave['_id']}, {'$set': {'duration_days': duration_days}})
        updated_count += 1

print(f'Added duration_days to {updated_count} leaves')
print('Database update completed successfully!')
