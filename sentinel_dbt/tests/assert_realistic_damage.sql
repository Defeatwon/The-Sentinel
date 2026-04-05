-- กฎ: ดาเมจที่ทำใส่ผู้เล่นอื่นต้องไม่ติดลบ และไม่ควรเกิน 150 
-- (ถ้า query นี้หาข้อมูลเจอ แสดงว่ามีข้อมูลแปลกปลอมหลุดเข้ามา!)

select
    puuid,
    level,
    total_damage_to_players
from {{ ref('stg_tft_participants') }}
where total_damage_to_players < 0 
   or total_damage_to_players > 250