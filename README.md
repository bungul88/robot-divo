# robot-divo

Monorepo robot untuk Tugas Praktikum Pendahuluan Version Control dan CI/CD.
Berisi pengendali PID (Python) dengan batas keluaran dan anti-windup.

## Struktur
- `hardware/` : skematik dan BOM (belum diisi)
- `firmware/` : kendali low level (belum diisi)
- `ros2_ws/src/robot_control/` : pengendali PID dan unit test
- `docker/`, `docs/` : lingkungan build dan dokumentasi (belum diisi)
- `.github/workflows/` : pipeline CI

## Instalasi
```bash
git clone https://github.com/bungul88/robot-divo.git
cd robot-divo
pip install pytest
```

## Build
Tidak perlu build karena kode ditulis dalam Python.

## Contoh pemakaian
Jalankan dari folder `ros2_ws/src/robot_control`:
```python
from pid import PID

pid = PID(kp=1.2, ki=0.4, kd=0.0, limit=100.0)
output = pid.update(setpoint=10, measured=0, dt=0.1)
print(output)
```

## Test
```bash
python -m pytest ros2_ws/src/robot_control
```

## CI
Unit test dijalankan otomatis pada Pull Request dan push ke `main`.
