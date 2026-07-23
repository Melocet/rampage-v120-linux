# Rampage INFINITE V120 Linux Dijital Ekran Sürücüsü

Bu proje, **Rampage INFINITE V120** (ve `5131:2007` USB HID çipini kullanan benzer) sıvı/hava soğutucuların üzerindeki 7-segment LED işlemci sıcaklık göstergesini Linux işletim sistemlerinde çalıştırmak için hazırlanmıştır.

Linux üzerinde varsayılan olarak çalışmayan veya ekranı **"HI"** yazısında takılı kalan soğutucular için doğrudan `hidapi` C kütüphanesi üzerinden iletişim kurar.

## Özellikler
* **Çakışmasız Çalışma:** Python `hid` modül çakışmalarını bypass etmek için sistemdeki `libhidapi-hidraw` C kütüphanesini doğrudan çağırır.
* **Geniş İşlemci Desteği:** AMD Ryzen (`k10temp`) ve Intel (`coretemp`) işlemci sıcaklıklarını `psutil` ile anlık okur.
* **Düşük Kaynak Kullanımı:** Arka planda yok denecek kadar az RAM ve CPU kullanır.

## Kurulum ve Kullanım

### 1. Gerekli Bağımlılıkları Yükleyin

    sudo apt update
    sudo apt install python3-hidapi python3-psutil

### 2. USB İzin Kurallarını Ekleme (udev Rule)
Sistem root (sudo) yetkisi istemeden USB porta erişebilsin diye şu komutları çalıştırın:

    echo 'SUBSYSTEM=="usb", ATTR{idVendor}=="5131", ATTR{idProduct}=="2007", MODE="0666"' | sudo tee /etc/udev/rules.d/99-rampage-v120.rules
    sudo udevadm control --reload-rules && sudo udevadm trigger

### 3. Çalıştırma

    python3 rampage_led.py

---

## Otomatik Başlatma (Systemd Servisi)

Sistem her açıldığında ekranın otomatik olarak devreye girmesi için:

1. Servis dosyasını oluşturun:

    sudo nano /etc/systemd/system/rampage-led.service

2. İçine şu satırları yapıştırın (*kullanıcı adınızı kontrol edin*):

    [Unit]
    Description=Rampage V120 Cooler LED Display
    After=multi-user.target

    [Service]
    Type=simple
    ExecStart=/usr/bin/python3 /home/melocet/rampage_led.py
    Restart=always
    RestartSec=3

    [Install]
    WantedBy=multi-user.target

3. Servisi etkinleştirin:

    sudo systemctl daemon-reload
    sudo systemctl enable --now rampage-led.service
