import json
import time
import subprocess
import os
from datetime import datetime

# สร้างไฟล์สมุดบันทึก (CSV) พร้อมใส่หัวคอลัมน์
csv_file = 'dbt_history.csv'
if not os.path.exists(csv_file):
    with open(csv_file, 'w') as f:
        f.write("timestamp,test_name,failures\n")

print("🚨 เริ่มเดินเครื่อง The Sentinel (กด Ctrl+C เพื่อหยุด)")

# สั่งให้ระบบวิ่งตรวจทุกๆ 5 วินาที แล้วจดเวลาลงสมุด
while True:
    # แอบรัน dbt test แบบเงียบๆ
    subprocess.run(["dbt", "test", "--profiles-dir", "."], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    try:
        # เปิดอ่านผลลัพธ์
        with open('target/run_results.json') as f:
            data = json.load(f)
        
        # ดึงเวลาปัจจุบัน
        current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        # จดลงสมุดบันทึก CSV (เอา if ออก เพื่อให้จดทุก Test)
        with open(csv_file, 'a') as f:
            for r in data['results']:
                f.write(f"{current_time},{r['unique_id']},{r.get('failures', 0)}\n")
        
        print(f"[{current_time}] บันทึกข้อมูลแล้ว...")
    except Exception as e:
        print("รอข้อมูล dbt...")
        
    time.sleep(5) # พัก 5 วินาทีแล้วตรวจใหม่