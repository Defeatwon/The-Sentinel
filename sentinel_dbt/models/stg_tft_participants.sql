-- ดึงข้อมูลจากไฟล์ Parquet ผ่าน DuckDB
with raw_data as (
    select * from {{ source('tft_raw', 'participants') }}
)

-- เลือกเฉพาะคอลัมน์ที่ต้องใช้ตรวจสอบความผิดปกติ
select
    puuid,
    gold_left,
    total_damage_to_players,
    level
from raw_data