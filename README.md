# python-concurrency-demo
# python-concurrency-demo
ชื่อ-สกุล: นางสาวณัฐรินีย์ แพประสิทธิ์
รหัสนักศึกษา: 6810110102

โปรเจกต์นี้เป็นตัวอย่างการใช้งาน Python Concurrency 3 รูปแบบ

## 1. Thread
ไฟล์: thread_demo.py  
ใช้สำหรับงาน I/O-bound เช่น การดาวน์โหลดไฟล์
รันในbash: python thread_demo.py

## 2. Asyncio
ไฟล์: asyncio_demo.py
ใช้สำหรับงาน async ที่ต้องรอหลายอย่างพร้อมกัน
รันในbash: python asyncio_demo.py

## 3. Process Pool
ไฟล์: process_pool_demo.py
ใช้สำหรับงาน CPU-bound เช่น การคำนวณ
รันในbash: python process_pool_demo.py

## สรุป ##
Thread เหมาะกับI/O , asyncio  async/non-blocking ,Process Pool งานคำนวณหนัก
