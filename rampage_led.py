import ctypes
import ctypes.util
import time
import psutil

VENDOR_ID = 0x5131
PRODUCT_ID = 0x2007

# HIDAPI C Kütüphanesi Yükleme
hidapi_path = ctypes.util.find_library('hidapi-hidraw') or ctypes.util.find_library('hidapi-libusb') or 'libhidapi-hidraw.so.0'
try:
    hid = ctypes.CDLL(hidapi_path)
except Exception as e:
    print(f"HIDAPI kütüphanesi yüklenemedi: {e}")
    exit(1)

hid.hid_init()

def get_cpu_temp():
    try:
        temps = psutil.sensors_temperatures()
        if 'k10temp' in temps:  # AMD Ryzen
            return int(temps['k10temp'][0].current)
        elif 'coretemp' in temps:  # Intel
            return int(temps['coretemp'][0].current)
    except Exception:
        pass
    return 40

handle = hid.hid_open(VENDOR_ID, PRODUCT_ID, None)

if not handle:
    print("Cihaz bulunamadı veya izin yok!")
    exit(1)

print("Rampage V120 LED Ekranı Devrede! Sıcaklık anlık olarak güncelleniyor...")

try:
    while True:
        temp = get_cpu_temp()
        
        # Mod 3 / Header 0x10 Paket Yapısı
        packet = (ctypes.c_ubyte * 9)(0x00, 0x10, temp, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00)
        
        res = hid.hid_write(handle, packet, ctypes.sizeof(packet))
        if res < 0:
            print("Veri yazma hatası!")
            
        time.sleep(1)

except KeyboardInterrupt:
    print("\nServis durduruldu.")
finally:
    hid.hid_close(handle)
    hid.hid_exit()
