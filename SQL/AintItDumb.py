import sqlite3
import random

DB_PATH = "Test-Demo.db"

conn = sqlite3.connect(DB_PATH)
conn.execute("PRAGMA foreign_keys = ON;")
cur = conn.cursor()

first_names = ["Alex", "Jordan", "Sam", "Taylor", "Morgan", "Casey", "Riley", "Jamie", "Quinn", "Avery"]
last_names = ["Smith", "Patel", "Kim", "Garcia", "Chen", "Nguyen", "Brown", "Davis", "Miller", "Wilson"]

users = [
    (1001, "Asta"),
    (1002, "Levi"),
]

for n in range(1, 101):
    name = f"{random.choice(first_names)} {random.choice(last_names)}"
    users.append((1003 + n, name))

equip_types = [
    "Oscilloscope Tektronix",
    "Digital Multimeter",
    "Laser Optics Kit",
    "Arduino Uno R3",
    "Function Generator",
    "DC Power Supply",
    "Spectrometer",
    "Breadboard Kit",
]
storage_types = ["Shelf", "Drawer", "Cabinet", "Bin"]

equipment = []
used_uids = set()

for i in range(1, 51):
    uid = f"{random.getrandbits(32):08X}"
    while uid in used_uids:
        uid = f"{random.getrandbits(32):08X}"
    used_uids.add(uid)

    name = f"{random.choice(equip_types)} #{i}"
    location = f"{random.choice(storage_types)} {random.choice('ABCD')}{random.randint(1, 6)}"
    equipment.append((uid, name, "0", location))

cur.executemany("INSERT OR IGNORE INTO Users (ID_num, Name_ID) VALUES (?, ?)", users)
cur.executemany(
    "INSERT OR IGNORE INTO Equipment (item_UID, Name, Is_loaned, Location) VALUES (?, ?, ?, ?)",
    equipment,
)

conn.commit()
conn.close()
print(f"Seeded {len(users)} users and {len(equipment)} equipment items.")