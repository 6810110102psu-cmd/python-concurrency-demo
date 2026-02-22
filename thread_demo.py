import threading
import time

def download_file(file_name):
    print(f"เริ่มดาวน์โหลด {file_name}")
    time.sleep(2)  # จำลองเวลารอ
    print(f"ดาวน์โหลด {file_name} เสร็จแล้ว")

files = ["file1.jpg", "file2.jpg", "file3.jpg"]

threads = []

for file in files:
    t = threading.Thread(target=download_file, args=(file,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("ดาวน์โหลดครบทุกไฟล์แล้ว")