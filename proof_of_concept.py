#匯入套件
import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
import easyocr
from datetime import datetime
from datetime import timezone
from datetime import timedelta
from time import sleep


reader = easyocr.Reader(["en"], gpu=False) #建立 OCR 辨識器
parked_vehicles = dict() #建立停車紀錄 Dictionary

def parking_lot_ocr(img_path:str, ntd_per_sec: int=2): #函式定義與參數
    results = reader.readtext(img_path, detail=0) #OCR 影像辨識
    entry_time = datetime.now(timezone.utc) + timedelta(hours=8) #取得進場時間
    entry_time_str = entry_time.strftime("%Y-%m-%d %H:%M:%S")
    car_plate = results[0] 
    #判斷車輛是否進場
    if car_plate not in parked_vehicles.keys(): 
        parked_vehicles[car_plate] = entry_time
        print(f"Welcome to the parking lot {car_plate}!")
        print(f"You entry time is: {entry_time_str}.")
        print(f"Parking fee is NT${ntd_per_sec} per second.")
    else: #車輛離場與停車費計算
        leaving_time = datetime.now(timezone.utc) + timedelta(hours=8)
        time_elapsed = leaving_time - parked_vehicles[car_plate] #計算停留時間
        seconds_elapsed = int(time_elapsed.total_seconds()) #將時間差轉換成秒數
        charge_amount = seconds_elapsed * ntd_per_sec #計算停車費
        #離場訊息與移除紀錄
        print(f"Bye bye bye {car_plate}!")
        print(f"Your vehicle stayed {seconds_elapsed} seconds.")
        print(f"You will be charged NT${charge_amount:,}.")
        parked_vehicles.pop(car_plate, None) #如果 Key 不存在，則回傳 None，避免 KeyError

parking_lot_ocr("data/5678.jpg")
print(parked_vehicles)

sleep(5)

parking_lot_ocr("data/5678.jpg")
print(parked_vehicles)

